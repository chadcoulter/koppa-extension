"""Extension project — koppa-extension.

Builds on the verified core (pinned copy in koppa_extension/core/, from
koppa-math/kappa_core) and adds extension pieces grouped functionally by the
survey's cheap first moves: retention_schema (E2), inspan (E12),
kappa_origin (E1). See PLAN.md and README.md.
"""

from .core import (
    Anchor, div_anchor, division_identity, one_over_zero_dx, zero_over_zero_dx,
    kappa_distinguished, collapse_recombines_exact,
    Prov, ZeroSource, resolve_typed, typed_vs_value_key_conflates,
    ResolutionState, classify_2x2, min_norm_zero_fiber, null_direction_invisible,
    four_states_demo, anchor_split, collapse_vs_anchor, first_difference_noise_var,
    saturation_demo, collapse_identity_demo,
)

__all__ = [
    "Anchor", "div_anchor", "division_identity", "one_over_zero_dx",
    "zero_over_zero_dx", "kappa_distinguished", "collapse_recombines_exact",
    "Prov", "ZeroSource", "resolve_typed", "typed_vs_value_key_conflates",
    "ResolutionState", "classify_2x2", "min_norm_zero_fiber",
    "null_direction_invisible", "four_states_demo", "anchor_split",
    "collapse_vs_anchor", "first_difference_noise_var", "saturation_demo",
    "collapse_identity_demo",
]
