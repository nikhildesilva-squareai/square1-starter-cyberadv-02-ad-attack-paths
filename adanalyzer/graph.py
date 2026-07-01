"""Build a directed permission graph from AD data."""

from __future__ import annotations

import networkx as nx
import pandas as pd


def build_graph(
    objects: pd.DataFrame,
    memberships: pd.DataFrame,
    permissions: pd.DataFrame,
) -> nx.DiGraph:
    """Construct a directed graph of AD relationships.

    Nodes represent AD objects (users, groups, computers, OUs, GPOs).
    Edges represent permissions or group memberships.

    Parameters
    ----------
    objects : pd.DataFrame
        AD objects with at least ``object_id``, ``object_type``, ``name``,
        ``is_admin`` columns.
    memberships : pd.DataFrame
        Group memberships with ``member_id``, ``group_id``,
        ``membership_type`` columns.
    permissions : pd.DataFrame
        Permissions with ``source_id``, ``target_id``,
        ``permission_type``, ``is_inherited`` columns.

    Returns
    -------
    nx.DiGraph
        Directed graph with node/edge attributes.
    """
    # TODO: create DiGraph, add nodes with attributes, add edges
    raise NotImplementedError("Implement build_graph")
