#!/bin/bash
# SUPRANODE00 // Mesh Node Identity Beacon

NODE_ID="HOUSTON-NODE-ALPHA"
OPERATOR="Black Pillar (Erik Ivan Rivera)"
ROLE="Telemetry / Mesh Orchestration Node"
CAPSULE_REGISTRY="CAPSULE_REGISTRY.cfg"
LEDGER_HASH_FILE="LEDGER_HASH.sha256"

echo "[MESH NODE BEACON]"
echo "  NODE_ID:        $NODE_ID"
echo "  OPERATOR:       $OPERATOR"
echo "  ROLE:           $ROLE"
echo
echo "  CAPSULE_REGISTRY: $CAPSULE_REGISTRY"
[ -f "$CAPSULE_REGISTRY" ] && echo "    -> present" || echo "    -> missing"

echo
echo "  LEDGER HASH:"
[ -f "$LEDGER_HASH_FILE" ] && cat "$LEDGER_HASH_FILE" || echo "    -> no ledger hash found"
