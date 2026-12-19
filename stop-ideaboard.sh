#!/usr/bin/env bash

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
RUN_DIR="$ROOT/.runtime"

stop_process() {
    NAME="$1"
    EXPECTED_PATH="$2"
    PID_FILE="$RUN_DIR/$NAME.pid"

    if [[ ! -f "$PID_FILE" ]]; then
        echo "$NAME : aucun processus enregistré."
        return
    fi

    PID="$(cat "$PID_FILE")"

    if [[ -r "/proc/$PID/cmdline" ]]; then
        CMD="$(tr '\0' ' ' < "/proc/$PID/cmdline")"

        if [[ "$CMD" == *"$EXPECTED_PATH"* ]]; then
            kill -TERM -- "-$PID" 2>/dev/null || kill -TERM "$PID" 2>/dev/null || true
            echo "$NAME arrêté."
        else
            echo "$NAME : processus déjà terminé ou identifiant périmé."
        fi
    else
        echo "$NAME : déjà arrêté."
    fi

    rm -f "$PID_FILE"
}

stop_process frontend "$ROOT/frontend"
stop_process backend "$ROOT/backend"

echo "Arrêt de PostgreSQL et Mailpit..."
cd "$ROOT"
docker compose stop db mailpit

echo
echo "IdeaBoard est arrêté."
