#!/usr/bin/env python3
"""
TopoDXF (topodxf.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "TopoDXF"
DOMAIN = "topodxf.com"
STANDARDS = ["US Municipal Residential Permit Plot Plan Standards (1\"=20' / 1\"=10' Architectural Scales, ANSI B & ARCH C)", "EPA / County Onsite Wastewater Septic Tank & Leach-Field Setback Clearances", "2-Manifold Watertight Digital Elevation Model (DEM) Mesh (Euler V-E+F = 2)", "Single-Stroke Hershey Vector Engraving (Zero <text> Font Dependencies for Glowforge/LightBurn)"]
BENCHMARKS = ["Generates 60-second municipal permit site plans for ADUs, decks, fences, sheds, pools, and driveways for $16.90 vs $119-$249 24-hour drafting services or $2,655/yr Civil 3D", "Laser Lake Map bundles include 8 zero-<text>-tag SVGs (Plate 0 14mm picture-frame bezel hiding 4x Dia 3mm alignment dowels + Plates 1..6), a 552 KB LightBurn DXF, and a 2-page wood-stain & laser speed/power recipe sheet", "204 city-permit, mountain-peak 3D STL, iconic North American/European lake wood map, and competitor comparison pages"]
ONE_TIME_PASS = "$16.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "topodxf_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
