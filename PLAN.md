# koppa-extension — plan

## Goal

Build the extension pieces on top of the pinned verified core, grouped
**functionally** (`core/` = the verified foundation; `extensions/<name>/` = one
survey experiment each), starting with the **cheap first moves**, and tightening
the core math as we go.

## Structure (functional, not experimental-number)

```
koppa_extension/
├── core/                          # pinned verified foundation (the `core` line)
│   ├── anchor.py  zeros.py  nonclosure.py  retention.py  __init__.py
└── extensions/
    ├── retention_schema/          # E2 — quotient non-injective vs anchor injective
    ├── inspan/                    # E12 — in-span invisible / out-of-span caught / min-norm erasure
    └── kappa_origin/              # E1 — κ as origin-indexed typed datum (start of full algebra)
lean/                              # kernel-checked proofs per extension (core Lean only)
verify/verify_all.py               # deterministic verifier: core sanity + all extension checks
MEASURED.json                      # written by verify_all.py (8 keys)
```

Each extension folder has: `__init__.py` (functional group), implementation,
a Lean proof (`lean/<NAME>_*.lean`), and its checks folded into
`verify/verify_all.py`. Extensions **import** `koppa_extension.core` rather than
re-implementing the pinned primitives.

## Cheap first moves (done)

1. **E2 retention schema** (done): quotient collapses at zero (non-injective);
   anchored pair injective at zero; recombination `q*b+r=a`. Python + Lean, in the
   8-key verifier.
2. **E12 in-span/out-of-span** (done): kernel directions invisible, out-of-span
   caught, min-norm erases the true null value. Python + Lean, in the verifier.
3. **E1 κ origin** (done as scaffold; **full algebra implemented + Python-verified**):
   κ injective by (origin,value), dispatch by origin. Full algebra: a total order
   + lattice on κ (order/lattice axioms) and the discrete↔continuous anchor law
   (anchor_split is the floor decomposition of the continuous v/d) — checked in
   verify_all.py (24/24). Lean kernel-check of the order/lattice is done
   (`lean lean/E1_KappaOrigin.lean` exits 0, no sorry/axiom); the ordered FIELD
   is also implemented — determinate κ form ℚ under origin-aware +/-/x/÷
   (`lean lean/E1b_KappaField.lean` structural layer + Python ℚ axioms;
   indeterminate origins propagate/outside the field).
4. **E12 prototype seed** (done): a concrete reflection + seed for the
   in-span/unspan theorem (N5 C7 boundary) in Lean — `lean/E12b_PrototypeSeed.lean`
   (2x2 M=[[1,1],[1,1]] rank-1 reflection, witnesses (1,-1)/(2,-2)/(0,0)/(1,0),
   min-norm erasure kernel-checked) + a Python check.

## Verification ladder (per piece)

- Python: deterministic checks, exact ints, exit 0; `verify/verify_all.py`.
- Lean: `lean lean/<file>.lean` exit 0, no `sorry`/`axiom`.
- MEASURED.json: 8 keys, deterministic, byte-identical re-run.

## Falsifiers

- Any verifier check failing → that piece is wrong.
- Lean nonzero exit or `sorry`/`axiom` → that piece is not kernel-checked.
- E1's order + lattice and ordered FIELD are claimed and verified (no sorry/axiom;
  field via Lean structural layer `lean/E1b_KappaField.lean` + Python ℚ axioms);
  indeterminate origins propagate/outside the field.

## Open / later

- More experiments from the survey landscape — each its own
  `extensions/<name>/` with Python checks + a Lean proof. (Not started; this is
  the one open plan item.)
