#!/bin/bash
# ==============================================================================
#  SUPRANODE00 // STATE-CRAFT BOOTSTRAP ENGINE
#  Regenerates Notice → Rebuilds Ledger → Runs Beacon → Optional Git Push
#  Target: Penguin (ChromeOS Linux)
# ==============================================================================

ROOT="$HOME/DEMIEN-CAPSULECRAFT"
cd "$ROOT" || exit 1

echo "[+] STATE-CRAFT BOOTSTRAP STARTED"
echo "----------------------------------------"

# 1. REGENERATE INTERNATIONAL NOTICE (RAW → TXT)
echo "[+] Regenerating INTERNATIONAL_NOTICE.txt"

awk -F'=' '
BEGIN {
    print "====================================================================="
    print "                 INTERNATIONAL NOTICE – STATE-CRAFT AS SOVEREIGN      "
    print "=====================================================================\n"
}
$1 ~ /^

\[IDENTITY\]

/ { section="IDENTITY"; next }
$1 ~ /^

\[INTENT\]

/   { section="INTENT";   next }
$1 ~ /^

\[LAW_UDHR\]

/ { section="UDHR";     print "\n[LEGAL BASIS – UDHR]"; next }
$1 ~ /^

\[LAW_ICCPR\]

/{ section="ICCPR";    print "\n[LEGAL BASIS – ICCPR]"; next }
$1 ~ /^

\[LAW_US\]

/   { section="US";       print "\n[LEGAL BASIS – UNITED STATES]"; next }
$1 ~ /^

\[LAW_DATA\]

/ { section="DATA";     print "\n[LEGAL BASIS – DATA & PRIVACY]"; next }
$1 ~ /^

\[DIRECTIVES\]

/{section="DIR";      print "\n[NOTICE DIRECTIVES]"; next }
$1 ~ /^

\[DISSEMINATION\]

/{section="DIS";   print "\n[DISSEMINATION CHANNELS]"; next }

section=="IDENTITY" && $1 ~ /NAME/   { gsub(/"/,"",$2); print "[IDENTITY] Name: " $2 }
section=="IDENTITY" && $1 ~ /ROLE/   { gsub(/"/,"",$2); print "           Role: " $2 }
section=="IDENTITY" && $1 ~ /DOMAIN/ { gsub(/"/,"",$2); print "         Domain: " $2 "\n" }

section=="INTENT" && $1 ~ /TEXT/     { gsub(/"/,"",$2); print "[INTENT] " $2 "\n" }

section=="UDHR" { gsub(/"/,"",$2); print " - UDHR: " $2 }
section=="ICCPR" { gsub(/"/,"",$2); print " - ICCPR: " $2 }
section=="US" { gsub(/"/,"",$2); print " - US Constitutional Anchor: " $2 }
section=="DATA" { gsub(/"/,"",$2); print " - Data & Privacy: " $2 }
section=="DIR" { gsub(/"/,"",$2); print " * Directive: " $2 }
section=="DIS" { gsub(/"/,"",$2); print " - Channel: " $2 }

END {
    print "\n====================================================================="
    print " This notice is issued for lawful recognition of identity, authorship,"
    print " and intent, and for constructive international notice via publication."
    print "====================================================================="
}
' INTERNATIONAL_NOTICE.raw > INTERNATIONAL_NOTICE.txt

sed -i '1s/^/[PROJECT] State-Craft as Sovereign – Rendering Polarities Source\n\n/' INTERNATIONAL
