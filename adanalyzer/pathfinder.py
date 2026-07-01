"""Find attack paths to privileged AD objects."""

from __future__ import annotations

import networkx as nx


def find_attack_paths(
    graph: nx.DiGraph,
    targets: list[str] | None = None,
) -> list[dict]:
    """Discover shortest attack paths from unprivileged nodes to admin targets.

    Parameters
    ----------
    graph : nx.DiGraph
        The AD permission graph built by :func:`build_graph`.
    targets : list[str] | None
        Specific target node IDs to search for.  If ``None``, automatically
        select all nodes where ``is_admin == 'true'``.

    Returns
    -------
    list[dict]
        Each dict describes one attack path with at least:
        ``source``, ``target``, ``path`` (list of node IDs),
        ``hops`` (int), and ``edges`` (list of permission types).
    """
    # TODO: identify admin targets, find shortest paths, return results
    raise NotImplementedError("Implement find_attack_paths")
