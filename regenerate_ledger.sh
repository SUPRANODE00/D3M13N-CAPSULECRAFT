#!/bin/bash
ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

echo "[+] Regenerating ledger bundle..."

cat INTERNATIONAL_NOTICE.raw \
    NDA_CAPSULE.txt \
    SOVEREIGN_IDENTITY_DECLARATION.txt \
    SOVEREIGN_OWNERSHIP_CERTIFICATE.txt \
    > LEDGER_BUNDLE.bin

sha256sum LEDGER_BUNDLE.bin > LEDGER_HASH.sha256
echo "[+] Ledger hash:"
cat LEDGER_HASH.sha256

if [ -n "$GPG_KEY_ID" ] && command -v gpg >/dev/null 2>&1; then
    echo "[+] Sealing ledger bundle with GPG key: $GPG_KEY_ID"
    gpg --local-user "$GPG_KEY_ID" --detach-sign --armor \
        --output LEDGER_BUNDLE.bin.sig \
        LEDGER_BUNDLE.bin
    echo "[+] Signature created: LEDGER_BUNDLE.bin.sig"
else
    echo "[=] Skipping cryptographic sealing (GPG_KEY_ID not set or gpg not available)."
fi
