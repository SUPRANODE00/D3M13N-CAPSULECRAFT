#!/bin/bash
# ==============================================================================
# State-Craft as Sovereign – International Notice Capsule
# Target: Penguin (ChromeOS Linux), using cat / sed / awk only
# ==============================================================================

REPO_DIR="$HOME/DEMIEN-CAPSULECRAFT"
mkdir -p "$REPO_DIR"
cd "$REPO_DIR" || exit 1

# 1. RAW NOTICE CAPSULE (LAW + IDENTITY + INTENT)
cat << 'RAWEOF' > INTERNATIONAL_NOTICE.raw
[IDENTITY]
NAME="Black Pillar (Erik Ivan Rivera)"
ROLE="Architect of multi-layer telemetry, mesh orchestration, and decentralized system design"
DOMAIN="Network architecture, geospatial modeling, repository-driven automation"

[INTENT]
TEXT="This notice establishes authorship, identity continuity, and operational intent regarding my technical works, architectures, and conceptual frameworks, including but not limited to the capsule known as 'State-Craft as Sovereign'."

[LAW_UDHR]
ARTICLE_6="Everyone has the right to recognition everywhere as a person before the law."
ARTICLE_12="No one shall be subjected to arbitrary interference with privacy, family, home or correspondence, nor to attacks upon honour and reputation."
ARTICLE_27_2="Everyone has the right to the protection of the moral and material interests resulting from any scientific, literary or artistic production of which they are the author."

[LAW_ICCPR]
ARTICLE_17="No one shall be subjected to arbitrary or unlawful interference with his privacy, family, home or correspondence, nor to unlawful attacks on his honour and reputation."
ARTICLE_19="Everyone shall have the right to freedom of expression; this right shall include freedom to seek, receive and impart information and ideas of all kinds, regardless of frontiers."

[LAW_US]
US_CONST_1ST="Right to publish notices, declarations, and communications."
US_CONST_4TH="Right to be secure against unreasonable searches and seizures."

[LAW_DATA]
GDPR_CORE="Data subjects retain rights to access, rectify, restrict, erase, and object to processing of their personal data."

[DIRECTIVES]
D1="All reviewing parties shall acknowledge receipt of this notice through their standard administrative channels."
D2="All recipients shall forward this notice to the appropriate internal department, compliance officer, or legal custodian."
D3="All parties shall preserve this notice in its original form without alteration."
D4="All parties shall recognize the author as the originator of the included intellectual and technical materials."

[DISSEMINATION]
CHANNEL_1="Publication in this repository as constructive public notice."
CHANNEL_2="Optional mirroring to public code forges and archival services."
CHANNEL_3="Optional notarization via cryptographic hash or external ledger."
RAWEOF

# 2. AWK: RENDER HUMAN-READABLE NOTICE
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

# 3. Branding
sed -i '1s/^/[PROJECT] State-Craft as Sovereign – Rendering Polarities Source\n\n/' INTERNATIONAL_NOTICE.txt

# 4. Output
echo "===== RENDERED INTERNATIONAL NOTICE ================================="
cat INTERNATIONAL_NOTICE.txt
echo "====================================================================="
