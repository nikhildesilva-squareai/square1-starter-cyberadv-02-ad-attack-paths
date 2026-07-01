#!/usr/bin/env python3
"""Entry point — Active Directory Attack Path Analyzer."""

from __future__ import annotations

import argparse
import sys

from adanalyzer import load_ad_objects, build_graph, find_attack_paths, assess_risk


def main(data_dir: str) -> None:
    """Run the full analysis pipeline."""
    print(f"[*] Loading AD data from {data_dir} ...")
    objects, memberships, permissions = load_ad_objects(data_dir)
    print(f"    Objects: {len(objects)}  Memberships: {len(memberships)}  Permissions: {len(permissions)}")

    print("[*] Building permission graph ...")
    graph = build_graph(objects, memberships, permissions)
    print(f"    Nodes: {graph.number_of_nodes()}  Edges: {graph.number_of_edges()}")

    print("[*] Searching for attack paths ...")
    paths = find_attack_paths(graph)
    print(f"    Found {len(paths)} attack path(s)")

    if not paths:
        print("[!] No attack paths found.")
        return

    print("[*] Scoring and ranking paths ...")
    report = assess_risk(paths)
    print()
    print(report.to_string(index=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AD Attack Path Analyzer")
    parser.add_argument("--data", default="dataset", help="Path to dataset directory")
    args = parser.parse_args()
    main(args.data)
