#!/bin/sh
# The short audit at one viewport (first run, Home, the first sitting, nav, practice, Sound it out): tools/ui_audit_quick.sh 412x915 [out dir] [port]
VP=$1; OUT=${2:-/tmp/sg-ui-audit}; PORT=${3:-5390}
cd "$(dirname "$0")/.."
mkdir -p "$OUT"
python3 tools/ui_audit.py --port $PORT --vp $VP --out $OUT --only drive --until L1.01 > $OUT/log-courses-$VP.txt 2>&1
for s in check_nav drive_practice drive_sayit; do python3 tools/ui_audit.py --port $PORT --vp $VP --out $OUT --script $s > $OUT/log-$s-$VP.txt 2>&1; done
