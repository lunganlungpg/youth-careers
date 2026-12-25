"""Youth careers: checks and simple mathematics for published figures."""

from .claims import load_claims, value
from .labour import job_change, relative_gap
from .proportions import difference, sample_size, wilson

__all__ = [
    "difference", "job_change", "load_claims", "relative_gap", "sample_size", "value",
    "wilson",
]
__version__ = "0.1.0"
