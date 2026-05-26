#!/bin/bash
echo "[CAPSULE] Rendering..."
# Ensure permissions
chmod +x ~/DEMIEN-CAPSULECRAFT/sync_matrix.sh
# Start the watchdog
nohup ~/DEMIEN-CAPSULECRAFT/watchdog.sh > ~/DEMIEN-CAPSULECRAFT/telemetry_logs/watchdog.log 2>&1 &
echo "[CAPSULE] Rendered. Monitoring active."
