"""Starter tests for the AD Attack Path Analyzer."""

from __future__ import annotations

import os
import networkx as nx
import pandas as pd
import pytest

from adanalyzer.loader import load_ad_objects
from adanalyzer.graph import build_graph
from adanalyzer.pathfinder import find_attack_paths


# ── test_load_ad_objects_returns_three_frames ────────────────────────────────

def test_load_ad_objects_returns_three_frames(tmp_path):
    """load_ad_objects should return three DataFrames from the CSVs."""
    # Create minimal CSVs
    (tmp_path / "ad_objects.csv").write_text(
        "object_id,object_type,name,distinguished_name,enabled,is_admin,last_logon,os_version\n"
        "OBJ-1,user,alice,CN=alice,true,false,2024-01-01,\n"
        "OBJ-2,group,Admins,CN=Admins,true,true,,\n"
    )
    (tmp_path / "group_memberships.csv").write_text(
        "member_id,group_id,membership_type\n"
        "OBJ-1,OBJ-2,direct\n"
    )
    (tmp_path / "permissions.csv").write_text(
        "source_id,target_id,permission_type,is_inherited\n"
        "OBJ-1,OBJ-2,GenericAll,false\n"
    )

    objects, memberships, permissions = load_ad_objects(str(tmp_path))

    assert isinstance(objects, pd.DataFrame)
    assert isinstance(memberships, pd.DataFrame)
    assert isinstance(permissions, pd.DataFrame)
    assert len(objects) == 2
    assert len(memberships) == 1
    assert len(permissions) == 1


# ── test_build_graph_creates_directed_graph ─────────────────────────────────

def test_build_graph_creates_directed_graph():
    """build_graph should produce a DiGraph with permission edges."""
    objects = pd.DataFrame({
        "object_id": ["OBJ-1", "OBJ-2", "OBJ-3"],
        "object_type": ["user", "group", "computer"],
        "name": ["alice", "Admins", "DC01"],
        "is_admin": ["false", "true", "false"],
    })
    memberships = pd.DataFrame({
        "member_id": ["OBJ-1"],
        "group_id": ["OBJ-2"],
        "membership_type": ["direct"],
    })
    permissions = pd.DataFrame({
        "source_id": ["OBJ-1", "OBJ-2"],
        "target_id": ["OBJ-3", "OBJ-3"],
        "permission_type": ["GenericAll", "WriteDACL"],
        "is_inherited": ["false", "false"],
    })

    graph = build_graph(objects, memberships, permissions)

    assert isinstance(graph, nx.DiGraph)
    assert graph.number_of_nodes() >= 3
    assert graph.number_of_edges() >= 2


# ── test_find_paths_returns_admin_paths ─────────────────────────────────────

def test_find_paths_returns_admin_paths():
    """find_attack_paths should find a 2-hop path to an admin node."""
    G = nx.DiGraph()
    G.add_node("OBJ-1", object_type="user", name="alice", is_admin="false")
    G.add_node("OBJ-2", object_type="computer", name="SRV01", is_admin="false")
    G.add_node("OBJ-3", object_type="group", name="Domain Admins", is_admin="true")

    G.add_edge("OBJ-1", "OBJ-2", permission_type="GenericAll")
    G.add_edge("OBJ-2", "OBJ-3", permission_type="DCSync")

    paths = find_attack_paths(G, targets=["OBJ-3"])

    assert len(paths) >= 1
    assert any(p["source"] == "OBJ-1" for p in paths)
