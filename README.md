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
| E12 in-span / out-of-span | `extensions/inspan/` | unmodeled actor in the kernel is invisible, out-of-span caught, min-norm erasure | `lean/E12_InSpan.lean` |
| E1 κ origin | `extensions/kappa_origin/` | κ as an origin-indexed typed datum; injective by (origin,value); dispatch by origin | `lean/E1_KappaOrigin.lean` (start of full algebra) |

E1 is the **start** of the full κ algebra: the order field and the
discrete↔continuous anchor law are the next extension, not yet claimed.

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
├── lean/                         # kernel-checked proofs (E2, E12, E1)
└── verify/verify_all.py          # deterministic verifier (core sanity + E2/E12/E1)
```

## Run it

```bash
# deterministic verifier (core sanity + every extension check), exit 0 on success
python3 verify/verify_all.py

# Lean proofs (kernel-checked, core Lean only — no Mathlib)
lean lean/E2_RetentionSchema.lean
lean lean/E12_InSpan.lean
lean lean/E1_KappaOrigin.lean
```

The verifier prints a PASS/FAIL line per check, writes `MEASURED.json` (8 keys),
and exits 0 only when every check passes. A non-zero exit, a Lean file that does
not compile, or a `sorry`/`axiom` in the extension Lean falsifies that piece.

## Status

- E2 retention schema — **verified** (Python + Lean).
- E12 in-span/out-of-span — **verified** (Python + Lean).
- E1 κ origin — **verified as a scaffold** (Python + Lean); the full algebra
  (order field, discrete↔continuous law) is next.

See `PLAN.md` for the structure and the ladder, and `Verify.md` for the exact
verification commands and the falsifier for each piece.
