"""Score and rank attack paths by risk."""

from __future__ import annotations

import pandas as pd


def assess_risk(paths: list[dict]) -> pd.DataFrame:
    """Score each attack path by hop count and permission severity.

    Parameters
    ----------
    paths : list[dict]
        Attack paths returned by :func:`find_attack_paths`.

    Returns
    -------
    pd.DataFrame
        One row per path with columns: ``source``, ``target``,
        ``hops``, ``severity_score``, ``risk_rating``, and ``path_detail``.
        Sorted by ``severity_score`` descending.
    """
    # TODO: assign severity weights to permission types, compute composite score
    raise NotImplementedError("Implement assess_risk")
