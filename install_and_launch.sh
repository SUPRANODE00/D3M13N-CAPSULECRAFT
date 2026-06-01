#!/bin/bash

echo "=== AXIS AUTOMATED DEPLOYMENT INITIALIZING ==="

# 1. Verify Multiplexer Dependency
if ! command -v tmux &> /dev/null; then
    echo "[!] Tmux not found. Provisions incoming..."
    sudo apt update && sudo apt install tmux -y
fi

# 2. Verify Backend Dependencies
if [ -f "package.json" ]; then
    echo "[+] Node.js dependencies found. Running installation sync..."
    npm install
fi

# 3. Establish Baseline Log Stream if not present
touch telemetry.log

# 4. Grant Execution and Execute Layout Matrix
chmod +x launch_axis_stack.sh monitor_continuity.sh
./launch_axis_stack.sh
