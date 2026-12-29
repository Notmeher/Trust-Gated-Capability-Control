"""Trust-Gated Capability Control (TGCC).

``method``       the final TGCC controller.
``gate``         the composite trust gate studied first, and the per-layer probes.
``experiments``  all experiments, grouped by research topic.
``llm``, ``data``, ``evaluation``  model access, datasets and streams, metrics and replay protocol.
"""

from tgcc.gate.controller import TGCCController, LayerState
from tgcc.gate.beta_belief import BetaBelief
from tgcc.gate.synergy import synergy_operator, DEFAULT_COUPLING
from tgcc.gate.composite import power_mean_composite
from tgcc.gate.hedge import HedgeWeights

__all__ = [
    "TGCCController",
    "LayerState",
    "BetaBelief",
    "synergy_operator",
    "DEFAULT_COUPLING",
    "power_mean_composite",
    "HedgeWeights",
]
