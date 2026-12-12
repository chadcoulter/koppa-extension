# koppa-extension

Extension work on the **koppa** core, built as a separate project so the pinned
verified core stays untouched and each survey experiment gets its own functional
home.

This is a new repo. It is public / self-contained: mock data, no secrets, no
sign-in, no external services.

## Functional grouping

The libraries are grouped by **what a piece is**, not by experiment number:

- `koppa_extension/core/` — the **pinned verified foundation**: the κ / quotient /
  anchor / non-closure / retention primitives already proven in `koppa-math/kappa_core`
  and `lean/KappaCore.lean`. Extensions **import** this rather than re-implement it.
- `koppa_extension/extensions/<name>/` — **one survey experiment per folder**, each
  with its own `__init__.py`, implementation, Lean proof, and checks. The `core` vs
  `extended` line is structural: `core/` is the foundation, each extension builds on it.

Current extensions (each starts cheap, then tightens):

| extension | folder | what it is | Lean |
|---|---|---|---|
| E2 retention schema | `extensions/retention_schema/` | collapsed quotient non-injective at zero; anchored pair injective; recombination `q*b+r=a` | `lean/E2_RetentionSchema.lean` |
| E12 in-span / out-of-span | `extensions/inspan/` | unmodeled actor in the kernel is invisible, out-of-span caught, min-norm erasure; prototype seed (N5 C7 2x2 reflection) | `lean/E12_InSpan.lean` + `lean/E12b_PrototypeSeed.lean` (prototype seed, kernel-checked) |
| E1 κ origin | `extensions/kappa_origin/` | κ as an origin-indexed typed datum; injective by (origin,value); dispatch by origin. **Full algebra:** total order + lattice on κ, the discrete↔continuous anchor law (anchor_split = floor decomposition of continuous v/d), and an ordered FIELD — determinate κ form ℚ under origin-aware +/−/×/÷ (indeterminate origins propagate) — Python-verified | `lean/E1_KappaOrigin.lean` (order+lattice kernel-checked) and `lean/E1b_KappaField.lean` (field structural layer kernel-checked) |

E1's order + lattice are kernel-checked in Lean and the anchor law is
Python-verified. The ordered FIELD is implemented: determinate κ form ℚ under
origin-aware +/−/×/÷ (field axioms + value-order compatible), with indeterminate
origins propagating and staying outside the field — Lean kernel-checks the κ
structural layer (`E1b_KappaField.lean`) and Python verifies the ℚ axioms.
The E12 prototype seed (N5 C7 boundary) is done — `lean/E12b_PrototypeSeed.lean` (kernel-checked) + a Python check. Next: the rest of the panel-identified list (math E1–E12 + applied E1–E8) is in `../koppa-math/RESEARCH_PLAN.md`; only the cheap first moves above are built here.

## Layout

```
koppa-extension/
├── README.md, PLAN.md, Verify.md
├── koppa_extension/
│   ├── core/                     # pinned verified foundation (import by extensions)
│   └── extensions/
│       ├── retention_schema/     # E2
│       ├── inspan/               # E12
│       └── kappa_origin/         # E1 (start)
├── lean/                         # kernel-checked proofs (E2, E12, E1, E1b)
└── verify/verify_all.py          # deterministic verifier (core sanity + E2/E12/E1)
```

## Run it

```bash
# deterministic verifier (core sanity + every extension check), exit 0 on success
python3 verify/verify_all.py

# Lean proofs (kernel-checked, core Lean only — no Mathlib)
lean lean/E2_RetentionSchema.lean
lean lean/E12_InSpan.lean
lean lean/E12b_PrototypeSeed.lean
lean lean/E1_KappaOrigin.lean
lean lean/E1b_KappaField.lean
```

The verifier prints a PASS/FAIL line per check, writes `MEASURED.json` (8 keys),
and exits 0 only when every check passes. A non-zero exit, a Lean file that does
not compile, or a `sorry`/`axiom` in the extension Lean falsifies that piece.

## Status

- E2 retention schema — **verified** (Python + Lean).
- E12 in-span/out-of-span — **verified** (Python + Lean), including the prototype seed (N5 C7 2x2 reflection, `E12b_PrototypeSeed.lean`).
- E1 κ origin — scaffold verified (Python + Lean); **full algebra now implemented
  and Python-verified (24/24):** a total order + lattice on κ (order/lattice
  axioms) and the discrete↔continuous anchor law (anchor_split is the floor
  decomposition of the continuous v/d, over the retention cases + seeded
  rationals). Lean kernel-check of the order/lattice is done
  (`lean lean/E1_KappaOrigin.lean` exits 0 with no sorry/axiom:
  refl/antisymm/trans/total + comm/assoc/idem/absorb); the ordered FIELD is
  implemented too — determinate κ form ℚ under origin-aware +/−/×/÷
  (`lean lean/E1b_KappaField.lean` kernel-checks the structural layer,
  Python verifies the ℚ field axioms + order compatibility), indeterminate
  origins propagating and outside the field. (E12 prototype seed — N5 C7 boundary — is done; next: the rest of the panel-identified list, in `../koppa-math/RESEARCH_PLAN.md`.)

See `PLAN.md` for the structure and the ladder, and `Verify.md` for the exact
verification commands and the falsifier for each piece.
