#!/bin/bash
ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

NAME="$1"
if [ -z "$NAME" ]; then
    echo "Usage: $0 <CAPSULE_NAME>"
    exit 1
fi

CERT_FILE="CERT_${NAME}.txt"

cat << CERTEOF > "$CERT_FILE"
[CAPSULE CERTIFICATE]
CAPSULE_NAME="${NAME}"
AUTHOR="Erik Ivan Rivera (Black Pillar)"
LINEAGE="State-Craft as Sovereign"

[DECLARATION]
This certificate affirms that the capsule named "${NAME}" is part of the
State-Craft capsule lineage and is authored and owned by Erik Ivan Rivera
(Black Pillar). It inherits the sovereign authorship, ownership, and
trademark protections declared in the sovereign ownership notice.

CERTEOF

if [ -f OWNERSHIP_NOTICE.block ]; then
    printf "\n" >> "$CERT_FILE"
    cat OWNERSHIP_NOTICE.block >> "$CERT_FILE"
fi

echo "[+] Generated certificate: $CERT_FILE"
