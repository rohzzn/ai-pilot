#!/bin/zsh
# Kiro's two repeats of Test 3 (extra check, Dec 7). Needs Kiro signed in first:
#   kiro-cli login --license pro --identity-provider <aws-portal-url> --region us-east-1 --use-device-flow
# Kiro may only write under ~/2026/phase2-runs/kiro, so the repeats run there as T03r1 and T03r2 and are then moved
# to their own folders (runs/kiro_rep1/T03, runs/kiro_rep2/T03). The official runs/kiro/T03 is not touched.
export PATH="$HOME/.local/bin:$PATH"
cd "$HOME/2026/pilottest/phase2/tools" || exit 1
if ! kiro-cli whoami >/dev/null 2>&1 || kiro-cli whoami 2>&1 | grep -qi 'not logged in'; then
  echo "Kiro is not signed in. Sign in first (see the top of this file), then run this again."; exit 1
fi
KIRO_MODEL=claude-opus-5.5 KIRO_EFFORT= caffeinate -i /usr/local/bin/python3 run_extra.py --cli kiro --tests T03r1 T03r2 --jobs 2 --fresh || exit 1
for n in 1 2; do
  [ -f ../runs/kiro/T03r$n/meta.json ] || { echo "T03r$n did not finish"; exit 1; }
  rm -rf ../runs/kiro_rep$n/T03; mkdir -p ../runs/kiro_rep$n && mv ../runs/kiro/T03r$n ../runs/kiro_rep$n/T03
  mkdir -p "$HOME/2026/phase2-runs/kiro_rep$n" && rm -rf "$HOME/2026/phase2-runs/kiro_rep$n/T03" && mv "$HOME/2026/phase2-runs/kiro/T03r$n" "$HOME/2026/phase2-runs/kiro_rep$n/T03"
done
"$HOME/2026/phase2-env/bin/python" grade_extra.py --cli kiro_rep1 kiro_rep2 --test T03
echo "Done. The three judgment items still need to be read and scored."
