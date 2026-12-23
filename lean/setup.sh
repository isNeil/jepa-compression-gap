#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
spec=Open172.lean
if [[ ! -e "$spec" ]]; then
  tmp=$(mktemp ./spec.XXXXXXXX)
  trap 'rm -f "$tmp"' EXIT
  curl -fsSL --retry 3 https://raw.githubusercontent.com/jsmy-CTH/predictive-representations/f194db5e445718a02d89e164c0434bbf58a406f0/questions/Open172.lean -o "$tmp"
  echo "544e07d93b3ad457d0e765005e9c604242499581eaf86f43f736fc10f423d76b  $tmp" | shasum -a 256 -c -
  mv "$tmp" "$spec"
fi
echo "544e07d93b3ad457d0e765005e9c604242499581eaf86f43f736fc10f423d76b  $spec" | shasum -a 256 -c -
lake exe cache get Mathlib.Probability.Distributions.Gaussian.Real Mathlib.MeasureTheory.Constructions.Pi Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse Mathlib.Data.Matrix.Mul Mathlib.Tactic.Ring Mathlib.Tactic.Linarith Mathlib.Tactic.LinearCombination Mathlib.Tactic.Positivity Mathlib.Tactic.FinCases
