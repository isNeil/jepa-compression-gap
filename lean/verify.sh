#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export LEAN_NUM_THREADS=1
echo '544e07d93b3ad457d0e765005e9c604242499581eaf86f43f736fc10f423d76b  Open172.lean' | shasum -a 256 -c -
lean --version
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = f897ebcf72cd16f89ab4577d0c826cd14afaafc7
build=$(mktemp -d "$PWD/.check.XXXXXXXX")
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build:$(lake env printenv LEAN_PATH)"
for mod in Open172 Algebra Bounds CompressionGap Sharpness; do
  echo "Compiling $mod"
  lean -j1 -DwarningAsError=true -o "$build/$mod.olean" "$mod.lean"
done
cat > "$build/Audit.lean" <<'LEAN'
import Sharpness
example : Open172.CompressionGap := Proof.op1
open Open172
example {a b c s r : ℝ} (hyp : strip a b c s) :
    (∀ d : ℕ, 0 < d → uniformBound a b c s r d) ↔
    r ≤ min ((top a b c)^2 - s^4) (a*gap a b c - 2*((b+c)/2)^2) :=
  Proof.optimal_gap hyp
#check Proof.optimal_gap
#print axioms Proof.op1
#print axioms Proof.sharp
#print axioms Proof.residual_ceiling
#print axioms Proof.threshold
#print axioms Proof.linear_ceiling
#print axioms Proof.penalties_iff
#print axioms Proof.optimal_gap
LEAN
lean -j1 -DwarningAsError=true "$build/Audit.lean" | tee "$build/report"
for thm in op1 sharp residual_ceiling threshold linear_ceiling penalties_iff optimal_gap; do
  grep -Fxq "'Proof.$thm' depends on axioms: [propext, Classical.choice, Quot.sound]" "$build/report"
done
echo "Verified."
