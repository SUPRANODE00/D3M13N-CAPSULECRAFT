#!/data/data/com.termux/files/usr/bin/bash
URL="https://script.google.com/macros/s/AKfycby7trnZRXPRSvSVEHF7GpPNbD-e29zF9Sl8VMlW44M/dev"

echo "--- 𖤐 NTS STREAM INJECTOR ACTIVE 𖤐 ---"
while true; do
    if [ -f live_telemetry.log ]; then
        # Process and deploy via pipeline
        cat live_telemetry.log | awk -F',' 'END {print "{\"source\":\"DEMIEN_CAPSULECRAFT\",\"timestamp\":\""$1"\",\"elevation\":\""$2"\",\"channel\":\""$3"\"}"}' | curl -s -L -X POST -H "Content-Type: application/json" -d @- "$URL"
        echo "[NTS Sync] Latest packet dispatched to Google Deployment ID."
    else
        echo "[NTS Wait] Awaiting live_telemetry.log generation..."
    fi
    sleep 5
done
