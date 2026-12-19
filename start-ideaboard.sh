#!/usr/bin/env bash
set -e

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
RUN_DIR="$ROOT/.runtime"

mkdir -p "$RUN_DIR"

echo "Démarrage de PostgreSQL et Mailpit..."
cd "$ROOT"
docker compose up -d db mailpit

echo "Attente des services Docker..."
DB_STATUS=""
MAILPIT_STATUS=""

for i in {1..30}; do
    DB_ID="$(docker compose ps -q db)"
    MAILPIT_ID="$(docker compose ps -q mailpit)"

    DB_STATUS="$(docker inspect -f '{{.State.Health.Status}}' "$DB_ID" 2>/dev/null || true)"
    MAILPIT_STATUS="$(docker inspect -f '{{.State.Health.Status}}' "$MAILPIT_ID" 2>/dev/null || true)"

    if [[ "$DB_STATUS" == "healthy" && "$MAILPIT_STATUS" == "healthy" ]]; then
        break
    fi
    sleep 1
done

if [[ "$DB_STATUS" != "healthy" || "$MAILPIT_STATUS" != "healthy" ]]; then
    echo "Erreur : PostgreSQL ou Mailpit n'est pas opérationnel."
    exit 1
fi

start_process() {
    NAME="$1"
    WORKDIR="$2"
    shift 2
    PID_FILE="$RUN_DIR/$NAME.pid"

    if [[ -f "$PID_FILE" ]] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
        echo "$NAME est déjà lancé."
        return
    fi

    rm -f "$PID_FILE"
    (cd "$WORKDIR" && exec setsid "$@") > "$RUN_DIR/$NAME.log" 2>&1 < /dev/null &
    echo "$!" > "$PID_FILE"
    echo "$NAME démarré."
}

start_process backend "$ROOT/backend" "$ROOT/backend/.venv/bin/uvicorn" app.main:app --reload
start_process frontend "$ROOT/frontend" "$ROOT/frontend/node_modules/.bin/vite" --host 127.0.0.1

echo
echo "IdeaBoard est démarré !"
echo "Frontend : http://127.0.0.1:5173"
echo "Backend  : http://127.0.0.1:8000"
echo "Mailpit  : http://127.0.0.1:8025"
