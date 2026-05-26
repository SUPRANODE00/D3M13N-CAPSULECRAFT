#!/bin/bash
# DEMIEN-CAPSULECRAFT: Fault-Tolerant Watchdog with Emergency Key Override

KILLSWITCH_FILE=".killswitch"
EMERGENCY_PASSKEY="SECURE_HALT_PROTOCOL_2026"

echo "[WATCHDOG] Initializing execution spine controller..."

while true; do
    # Check if the emergency kill file exists and contains the correct validation passkey
    if [ -f "$KILLSWITCH_FILE" ]; then
        TOKEN_CONTENT=$(cat "$KILLSWITCH_FILE" | tr -d '[:space:]')
        if [ "$TOKEN_CONTENT" = "$EMERGENCY_PASSKEY" ]; then
            echo "=== [EMERGENCY DEACTIVATION DETECTED] ==="
            echo "[WATCHDOG] Valid override passkey confirmed. Shutting down continuity loop safely."
            # Clean up the transient signal file
            rm -f "$KILLSWITCH_FILE"
            break
        fi
    fi

    echo "[WATCHDOG] Inducing continuity node-lock. Launching engine..."
    python3 agent_engine.py
    
    echo "[WATCHDOG] Node disrupted or dropped! Restarting loop in 3 seconds..."
    sleep 3
done
