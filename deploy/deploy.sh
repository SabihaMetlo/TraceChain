#!/usr/bin/env bash
# Runs on the AWS server. GitHub Actions copies it there and starts it after every successful CI run on main.
set -euo pipefail
cd "$(dirname "$0")"

compose() { docker compose -f docker-compose.prod.yml "$@"; }

if [ ! -f .env ]; then
  echo "There is no .env file in $(pwd). Create it from deploy/.env.example first."
  exit 1
fi

echo "Downloading the new version"
compose pull

echo "Updating the database"
compose run --rm -T --no-deps --user root backend sh -c \
  'if [ -d prisma/migrations ]; then npx prisma migrate deploy; else echo "No migrations yet"; fi'

echo "Starting the new version"
compose up -d --remove-orphans --wait --wait-timeout 120
compose restart caddy

docker image prune -af
compose ps
