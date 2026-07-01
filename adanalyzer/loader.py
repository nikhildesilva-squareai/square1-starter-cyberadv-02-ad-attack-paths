"""Load Active Directory CSV exports into DataFrames."""

from __future__ import annotations

import pandas as pd


def load_ad_objects(
    dir_path: str,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load the three AD dataset CSVs from *dir_path*.

    Returns
    -------
    objects : pd.DataFrame
        Contents of ``ad_objects.csv``.
    memberships : pd.DataFrame
        Contents of ``group_memberships.csv``.
    permissions : pd.DataFrame
        Contents of ``permissions.csv``.
    """
    # TODO: read ad_objects.csv, group_memberships.csv, permissions.csv
    raise NotImplementedError("Implement load_ad_objects")
