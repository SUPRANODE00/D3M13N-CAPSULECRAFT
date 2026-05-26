#!/bin/bash
# SUPRANODE00 // Pattern Watch – Local Signature Scanner

SIGNATURE='STATE-CRAFT AS SOVEREIGN'
ROOT_DIR="${1:-$HOME}"

echo "[+] PATTERN WATCH"
echo "    Signature: \"$SIGNATURE\""
echo "    Scope:     $ROOT_DIR"
echo "----------------------------------------"

grep -RIn --binary-files=without-match "$SIGNATURE" "$ROOT_DIR" 2>/dev/null || echo "[+] No matches found in scope."
