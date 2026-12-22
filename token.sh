#!/bin/bash
# Logs in and prints only the token: bash token.sh amina@example.com practice-pass
set -euo pipefail
curl -fsS http://localhost:8000/auth/login -d "username=$1" -d "password=$2" |
  python3 -c "import json, sys; print(json.load(sys.stdin)['access_token'])"
