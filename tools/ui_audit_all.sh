#!/bin/sh
# Run the whole UI audit at one viewport: tools/ui_audit_all.sh 360x640 [out dir] [port]
VP=$1; OUT=${2:-/tmp/sg-ui-audit}; PORT=${3:-5390}
cd "$(dirname "$0")/.."
mkdir -p "$OUT"
python3 tools/ui_audit.py --port $PORT --vp $VP --out $OUT --only drive,levels,session --until L1.02 > $OUT/log-courses-$VP.txt 2>&1
for s in check_nav drive_practice drive_sayit; do python3 tools/ui_audit.py --port $PORT --vp $VP --out $OUT --script $s > $OUT/log-$s-$VP.txt 2>&1; done
