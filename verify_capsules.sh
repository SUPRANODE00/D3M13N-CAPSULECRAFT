#!/bin/bash
ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

echo "[+] CAPSULE INTEGRITY VERIFIER"
echo "----------------------------------------"

REQUIRED_FILES=(
  "INTERNATIONAL_NOTICE.raw"
  "INTERNATIONAL_NOTICE.txt"
  "NDA_CAPSULE.txt"
  "LEDGER_BUNDLE.bin"
  "LEDGER_HASH.sha256"
)

for f in "${REQUIRED_FILES[@]}"; do
    if [ -f "$f" ]; then
        echo "[OK] $f present"
    else
        echo "[!!] $f MISSING"
    fi
done

if [ -f LEDGER_BUNDLE.bin ] && [ -f LEDGER_HASH.sha256 ]; then
    echo
    echo "[+] Verifying ledger hash..."
    sha256sum -c LEDGER_HASH.sha256 2>/dev/null || echo "[!!] Ledger hash mismatch or invalid."
else
    echo
    echo "[!!] Cannot verify ledger hash (missing bundle or hash file)."
fi

echo "----------------------------------------"
echo "[+] VERIFICATION COMPLETE"
