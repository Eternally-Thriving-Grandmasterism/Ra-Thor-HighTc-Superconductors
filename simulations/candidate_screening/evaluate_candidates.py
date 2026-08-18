#!/usr/bin/env python3
"""
Ra-Thor-HighTc-Superconductors — Candidate Evaluation Scaffold
PATSAGi / TOLC 8

Simple ranked list structure for tracking predicted vs confirmed ambient high-Tc materials.
"""

from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Candidate:
    name: str
    family: str
    tc_ambient_K: Optional[float]
    confirmed: bool
    reference: str
    notes: str = ""


def rank(candidates: List[Candidate]) -> List[Candidate]:
    def key(c: Candidate):
        score = (c.tc_ambient_K or 0) + (200 if c.confirmed else 0)
        return -score
    return sorted(candidates, key=key)


if __name__ == "__main__":
    cands = [
        Candidate("Hg-1223 (PQP)", "cuprate", 151.0, True, "Chu et al. PNAS 2026", "pressure-quench record"),
        Candidate("YRu3B2", "kagome", 3.4, True, "SuperC 2026", "ML-predicted then confirmed"),
        Candidate("Example predicted", "hydride-like", None, False, "—", "replace with real screened hits"),
    ]
    print("Ranked candidates (confirmed high ambient Tc first):\n")
    for c in rank(cands):
        status = "CONFIRMED" if c.confirmed else "predicted"
        tc = f"{c.tc_ambient_K} K" if c.tc_ambient_K else "—"
        print(f"  {c.name:22} {tc:8} [{status}]  {c.reference}")
