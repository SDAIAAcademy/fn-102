#!/usr/bin/env bash
# Run every solution in one workspace and print one line per lab.
source "$(dirname "$0")/common.sh"
failed=0
for s in S1_1 S1_2 S1_3 S1_4 S2_1 S2_2 S2_3 S2_4 S3_1 S3_2 S3_3 S3_4; do
  if bash "$SOL/$s.sh" > "$WS/$s.log" 2>&1 && tail -n 1 "$WS/$s.log" | grep -q '^PASS'; then
    echo "$s PASS"
  else
    echo "$s FAIL (see $WS/$s.log)"
    failed=1
  fi
done
echo "workspace: $WS"
exit $failed
