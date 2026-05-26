#!/bin/bash
ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

NOTICE_BLOCK="OWNERSHIP_NOTICE.block"
TARGETS=(
  "INTERNATIONAL_NOTICE.txt"
  "NDA_CAPSULE.txt"
  "SOVEREIGN_IDENTITY_DECLARATION.txt"
  "SOVEREIGN_OWNERSHIP_CERTIFICATE.txt"
)

if [ ! -f "$NOTICE_BLOCK" ]; then
    echo "[!!] Ownership notice block missing: $NOTICE_BLOCK"
    exit 1
fi

for f in "${TARGETS[@]}"; do
    if [ -f "$f" ]; then
        if ! grep -q "SOVEREIGN OWNERSHIP NOTICE" "$f"; then
            echo "[+] Injecting ownership notice into $f"
            printf "\n\n" >> "$f"
            cat "$NOTICE_BLOCK" >> "$f"
        else
            echo "[=] Ownership notice already present in $f"
        fi
    else
        echo "[!!] Skipping missing file: $f"
    fi
done

echo "[+] Ownership notice injection complete."
