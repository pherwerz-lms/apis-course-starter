#!/bin/bash
# Gives you an empty database called shop in the container api-db: bash fresh-db.sh
set -euo pipefail
if ! docker inspect api-db > /dev/null 2>&1; then
  docker run -d --name api-db -e POSTGRES_PASSWORD=practice -v api-data:/var/lib/postgresql \
    -p 127.0.0.1:5432:5432 postgres:18.7 > /dev/null
fi
docker start api-db > /dev/null
until docker exec api-db pg_isready -q -h 127.0.0.1 -U postgres; do sleep 1; done
docker exec api-db psql -q -U postgres -c "SET client_min_messages = warning" \
  -c "DROP DATABASE IF EXISTS shop WITH (FORCE)" -c "CREATE DATABASE shop"
echo "The database shop is empty and ready"
