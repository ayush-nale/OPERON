#!/usr/bin/env bash
# Stop the OPERON backend stack. Preserves the postgres data volume
# (operon-db-data) so seeds survive across restarts.
set -e
cd "$(dirname "$0")/../.."   # repo root
docker compose down
echo "[stop_all] stopped. (volume operon-db-data preserved)"
