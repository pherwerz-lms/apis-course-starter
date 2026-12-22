#!/usr/bin/env bash
# Makes the evidence for the project: bash proof.sh
# It DELETES the data of this Compose project first, and starts everything from nothing.
set -uo pipefail
exec < /dev/null

# --- Fill in these lines for your own service. ID stands for the number of the task. ---
APP=library                          # the folder with your code
SEED="python -m library.sample"      # puts a few invented rows and the accounts into the database
LOGIN=/auth/login
EMAIL=librarian@example.com          # an account that may order the slow job
PASSWORD=practice-pass
ORDER=/reports/overdue               # POST here orders the slow job
BODY='{"day": "2099-01-01"}'
STATE=/reports/overdue/ID            # GET here shows its status
STREAM=/reports/overdue/ID/events    # GET here streams
# --- Nothing below needs a change. ---

URL=http://localhost:8000
mkdir -p evidence

say() { printf '\n$ %s\n' "$*"; }
run() { say "$*"; "$@" 2>&1; }
ready() { for _ in $(seq 60); do curl -fs -o /dev/null "$URL/health" && return; sleep 1; done; echo "The service does not answer at $URL/health"; }
number() { python3 -c 'import json,sys; print(json.load(sys.stdin)["id"])'; }
order() { curl -s -w '\nstatus code %{http_code}\n' -H "Authorization: Bearer $TOKEN" --json "$BODY" "$URL$ORDER"; }
state() { curl -s -H "Authorization: Bearer $TOKEN" "$URL${STATE/ID/$ID}"; echo; }
until_state() { for _ in $(seq 90); do state | grep -q "\"$1\"" && return; sleep 0.5; done; echo "The task never became $1"; }

echo "1 of 4: from nothing (this takes a minute or two)"
{
  run docker compose down -v
  run docker compose build --quiet
  run docker compose run --rm api alembic upgrade head
  run docker compose up -d
  ready
  say "docker compose exec api $SEED"
  # shellcheck disable=SC2086
  docker compose exec -T api $SEED < /dev/null 2>&1
  run docker compose ps -a --format 'table {{.Service}}\t{{.Status}}'
  run curl -s -i "$URL/health"
} > evidence/start.txt

TOKEN=$(curl -s --data-urlencode "username=$EMAIL" --data-urlencode "password=$PASSWORD" "$URL$LOGIN" \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["access_token"])' 2> /dev/null)
[ -n "$TOKEN" ] || { echo "No token from $LOGIN. Look at EMAIL, PASSWORD and evidence/start.txt"; exit 1; }

echo "2 of 4: a task that survives"
{
  run docker compose stop worker
  say "POST $ORDER"
  answer=$(order)
  echo "$answer"
  ID=$(echo "$answer" | head -n 1 | number)
  run docker compose restart db api
  ready
  say "GET $STATE after the restart"
  state
  run docker compose start worker
  until_state running
  run docker compose kill worker
  say "GET $STATE after the worker was killed"
  state
  run docker compose start worker
  until_state done
  say "GET $STATE at the end"
  state
} > evidence/worker.txt

echo "3 of 4: the stream"
{
  ID=$(order | head -n 1 | number)
  say "GET $STREAM"
  curl -s -N -i --max-time 60 -H "Authorization: Bearer $TOKEN" "$URL${STREAM/ID/$ID}"
} > evidence/stream.txt

echo "4 of 4: Ruff, mypy and pytest"
{
  run uv run ruff check .
  run uv run mypy "$APP"
  run uv run pytest
} > evidence/checks.txt

echo "Now read the four files in evidence/."
