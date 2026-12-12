import Init

/-!
# E1 — κ as an origin-indexed typed datum (start; full algebra next)

κ is tagged by its ORIGIN (intrinsic / inherited_shared / inherited_independent /
nonzero). κ is injective by (origin, value): different origins are different κ even
at the same value, and the origin decides the dispatch (shared cancels;
independent/intrinsic indeterminate; nonzero retains). This is the start of the
full algebra — the order field and the discrete↔continuous anchor law are the next
extension, not yet built. Kernel-checked, core Lean only.
-/

inductive Origin where
  | intrinsic | inheritedShared | inheritedIndependent | nonzero
  deriving DecidableEq, Repr

structure KappaO where
  origin : Origin
  value : Int
  deriving DecidableEq, Repr

/-- κ is injective by (origin, value): same pair iff equal. -/
theorem kappaO_injective {o1 v1 o2 v2} :
    (KappaO.mk o1 v1 = KappaO.mk o2 v2) ↔ (o1 = o2 ∧ v1 = v2) := by
  constructor
  · intro h
    exact ⟨congrArg KappaO.origin h, congrArg KappaO.value h⟩
  · intro h
    rcases h with ⟨rfl, rfl⟩
    rfl

/-- Different origins are different κ even at the same value (0). -/
theorem different_origin_same_value_distinguishable :
    KappaO.mk Origin.intrinsic 0 ≠ KappaO.mk Origin.inheritedShared 0 := by
  intro h
  have hz : Origin.intrinsic = Origin.inheritedShared := congrArg KappaO.origin h
  cases hz

/-- Typed dispatch by origin: shared cancels; independent/intrinsic indeterminate;
    nonzero retains. -/
def resolveO (k : KappaO) : String :=
  match k.origin with
  | .inheritedShared => "ratio"
  | .inheritedIndependent | .intrinsic => "indeterminate"
  | .nonzero => "retain"

theorem shared_cancels (v : Int) : resolveO (KappaO.mk .inheritedShared v) = "ratio" := rfl
theorem independent_indeterminate :
    resolveO (KappaO.mk .inheritedIndependent 0) = "indeterminate" := rfl
theorem intrinsic_indeterminate :
    resolveO (KappaO.mk .intrinsic 0) = "indeterminate" := rfl
theorem nonzero_retains (v : Int) : resolveO (KappaO.mk .nonzero v) = "retain" := rfl

#eval KappaO.mk Origin.intrinsic 0
#eval resolveO (KappaO.mk .inheritedShared 7)
