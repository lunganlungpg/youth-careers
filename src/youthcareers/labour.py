"""Jobs created and lost, and how one group falls behind another."""


def job_change(created, displaced, employed):
    """Net change and churn (created plus displaced), as shares of all employed."""
    if employed <= 0:
        raise ValueError("employed must be positive")
    return (created - displaced) / employed, (created + displaced) / employed


def relative_gap(before, after, other_before, other_after):
    """How far a group is from where it would be had it kept pace with another group.

    -0.19 means 19% below. Only the growth of the two groups matters, not their size.
    """
    if min(before, after, other_before, other_after) <= 0:
        raise ValueError("all four numbers must be positive")
    return (after / before) / (other_after / other_before) - 1
