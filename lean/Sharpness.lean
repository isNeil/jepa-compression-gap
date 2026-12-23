import CompressionGap
open Open172 Matrix
namespace Proof
/-- The residual-only witness forces the threshold, even in dimension one.
    This uses no strip assumption, so it applies at the boundary too. -/
theorem residual_ceiling {a b c s r : ℝ} (h : uniformBound a b c s r 1) :
    r ≤ (top a b c)^2 - s^4 := by
  let H : Mat 1 := (s^2) • (1 : Mat 1)
  have hv : valid s 0 0 1 H := by
    constructor
    · simp [gram]
    · intro x
      simp only [Fin.sum_univ_one, H, Matrix.smul_apply, Matrix.one_apply_eq, smul_eq_mul]
      exact le_of_eq (by ring)
  have e := h 0 0 1 H hv
  simp [sqF, compression, gram, H] at e
  linarith only [e]

theorem threshold {a b c s r : ℝ} (hr : 0 < r)
    (h : uniformBound a b c s r 1) (ht : 0 ≤ top a b c) :
    s^2 < top a b c := by
  have he := residual_ceiling h
  by_contra! hle
  have hm := mul_self_le_mul_self ht hle
  nlinarith only [hm,hr,he]
end Proof
#print axioms Proof.residual_ceiling
#print axioms Proof.threshold
