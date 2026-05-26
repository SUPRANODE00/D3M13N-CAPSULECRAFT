#!/bin/bash
WEBAPP_URL="https://script.google.com/macros/s/AKfycbzQ9z0oV7mFIDv1yUwyJxl6umRPWCedYi1KtZj2-hl8FiPAUHW1i8Gw3w_Ox3SkojiS/exec"
IPFS_PEER_ID=$(ipfs id -f '<id>' 2>/dev/null || echo "LOCAL_NODE_OFFLINE")
RUNNER_PID=$(pgrep -f "run.sh" | head -n 1)
WATCHDOG_PID=$(pgrep -f "watchdog.sh" | head -n 1)
[ -z "$RUNNER_PID" ] && RUNNER_PID="0"
[ -z "$WATCHDOG_PID" ] && WATCHDOG_PID="0"
TARGET_LOG="$HOME/DEMIEN-CAPSULECRAFT/telemetry_logs/matrix_output.log"

if [ -f "$TARGET_LOG" ]; then
    grep "POLE:" "$TARGET_LOG" | while read -r line; do
        POLE_TYPE=$(echo "$line" | awk -F'POLE: ' '{print $2}' | awk '{print $1}')
        ORIGIN_NODE=$(echo "$line" | awk -F'ORIGIN:' '{print $2}' | awk '{print $1}')
        COSPAR_ID=$(echo "$line" | awk -F'COSPAR:' '{print $2}' | awk -F']' '{print $1}')
        WAVE_FREQ=$(echo "$line" | awk -F'DATA:' '{print $2}' | awk '{print $1}')
        PRIV_STATE=$(echo "$line" | grep -q "PRIVILEGE:" && echo "$line" | awk -F'PRIVILEGE:' '{print $2}' | awk -F']' '{print $1}' || echo "NONE")
        
        curl -L -s -X POST "$WEBAPP_URL" -H "Content-Type: application/json" -d "{
          \"ipfs_id\": \"$IPFS_PEER_ID\",
          \"runner_pid\": \"$RUNNER_PID\",
          \"watchdog_pid\": \"$WATCHDOG_PID\",
          \"pole_type\": \"$POLE_TYPE\",
          \"origin_node\": \"$ORIGIN_NODE\",
          \"cospar_id\": \"$COSPAR_ID\",
          \"wave_frequency\": \"$WAVE_FREQ\",
          \"privilege_state\": \"$PRIV_STATE\",
          \"radiology_vector\": \"NORTH_FACE_180\",
          \"drone_mesh_status\": \"ENCRYPTED_COLLOCATED\",
          \"ep_channel_state\": \"ACTIVE_EVOKED\"
        }" > /dev/null
    done
fi
