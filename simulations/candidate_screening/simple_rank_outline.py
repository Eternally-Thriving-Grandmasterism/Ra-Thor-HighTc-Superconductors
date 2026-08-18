#!/usr/bin/env python3
"""
Simple candidate ranking outline
Ra-Thor-HighTc-Superconductors — PATSAGi scaffold

Illustrative only. Real screening uses trained models + DFT + experimental filters.
"""

candidates = [
    {"name": "Hg-1223 (PQP)", "tc_ambient": 151, "confirmed": True, "notes": "Chu et al. 2026"},
    {"name": "Example ML hit", "tc_ambient": None, "confirmed": False, "notes": "Replace with real screened list"},
]

def rank_key(c):
    # Prefer confirmed high ambient Tc
    score = (c["tc_ambient"] or 0) + (100 if c["confirmed"] else 0)
    return -score

if __name__ == "__main__":
    for c in sorted(candidates, key=rank_key):
        status = "CONFIRMED" if c["confirmed"] else "predicted"
        print(f"{c['name']:20} Tc={c['tc_ambient']}  [{status}]  {c['notes']}")
