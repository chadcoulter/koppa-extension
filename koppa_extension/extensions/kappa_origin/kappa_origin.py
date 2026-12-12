"""E1 — κ as an origin-indexed typed datum + full algebra (start).

κ is tagged by its ORIGIN (where the zero/boundary came from): intrinsic (the
structure itself is zero), inherited_shared (a shared factor cancels),
inherited_independent (an independent zero), or nonzero (a retained value). κ is
injective by (origin, value): different origins are different κ even at the same
value, and the origin decides the dispatch (shared cancels; independent/intrinsic
indeterminate; nonzero retains). This is the start of the full algebra — the order
field and the discrete↔continuous anchor law are the next extension, not yet built.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Origin(Enum):
    INTRINSIC = "intrinsic"                        # the structure itself is zero
    INHERITED_SHARED = "inherited_shared"           # a shared factor cancels
    INHERITED_INDEPENDENT = "inherited_independent"  # an independent zero
    NONZERO = "nonzero"                            # a retained value


@dataclass(frozen=True)
class KappaO:
    origin: Origin
    value: int


def kappa_injective_by_origin_value(o1, v1, o2, v2) -> bool:
    """Same (origin, value) iff same κ (injective by origin+value)."""
    return (KappaO(o1, v1) == KappaO(o2, v2)) == (o1 == o2 and v1 == v2)


def different_origin_same_value_distinguishable() -> bool:
    return KappaO(Origin.INTRINSIC, 0) != KappaO(Origin.INHERITED_SHARED, 0)


def resolve_by_origin(k: KappaO):
    """Typed dispatch by origin: shared cancels; independent/intrinsic indeterminate;
    nonzero retains."""
    if k.origin is Origin.INHERITED_SHARED:
        return ("ratio", k.value)
    if k.origin in (Origin.INHERITED_INDEPENDENT, Origin.INTRINSIC):
        return ("indeterminate",)
    return ("retain", k.value)


def retain(k: KappaO) -> KappaO:
    """κ keeps (origin, value)."""
    return k


def schema() -> dict:
    return {
        "injective_by_origin_value": kappa_injective_by_origin_value(
            Origin.INTRINSIC, 0, Origin.INHERITED_SHARED, 0),
        "different_origin_same_value_distinguishable":
            different_origin_same_value_distinguishable(),
        "shared_cancels": resolve_by_origin(KappaO(Origin.INHERITED_SHARED, 7)) == ("ratio", 7),
        "independent_indeterminate":
            resolve_by_origin(KappaO(Origin.INHERITED_INDEPENDENT, 0)) == ("indeterminate",),
        "intrinsic_indeterminate":
            resolve_by_origin(KappaO(Origin.INTRINSIC, 0)) == ("indeterminate",),
        "nonzero_retains": resolve_by_origin(KappaO(Origin.NONZERO, 5)) == ("retain", 5),
        "next": "order field + discrete↔continuous anchor law (not yet built)",
    }
