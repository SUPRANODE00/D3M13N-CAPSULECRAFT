#!/bin/bash
ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

NODE_ID="HOUSTON-NODE-ALPHA"
OPERATOR="Black Pillar (Erik Ivan Rivera)"
ROLE="Telemetry / Mesh Orchestration Node"

LEDGER_HASH_FILE="LEDGER_HASH.sha256"

TS=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
HASH_VALUE="UNKNOWN"

if [ -f "$LEDGER_HASH_FILE" ]; then
    HASH_VALUE=$(cut -d' ' -f1 "$LEDGER_HASH_FILE")
fi

echo "MESH_PRESENCE ts=\"$TS\" node_id=\"$NODE_ID\" operator=\"$OPERATOR\" role=\"$ROLE\" ledger_hash=\"$HASH_VALUE\""
