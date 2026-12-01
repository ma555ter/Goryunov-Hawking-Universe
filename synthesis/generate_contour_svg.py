#!/usr/bin/env python3
"""
Zero-Dependency SVG Generator for the Unified 504-Tick Contour (Euler-kernel v2.0)
Renders: Omega = 0/0 core, Z_7 7-gate ring, 72 golden turns (7x72=504),
PSL(2,7) triality sectors (3x168=504), and Horizon N = 287 closure.
"""
import math
import os

def build_svg(out_path="synthesis/contour_504.svg"):
    w, h = 920, 440
    cx, cy = 265.0, 225.0
    s = [
        f'<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="background:#0d1117;font-family:monospace">',
        '<rect x="12" y="12" width="896" height="416" rx="10" fill="#161b22" stroke="#30363d"/>',
        '<text x="460" y="36" fill="#58a6ff" font-size="14" font-weight="bold" text-anchor="middle">UNIFIED 504-TICK CONTOUR: GORYUNOV-HAWKING UNIVERSE (EULER-KERNEL v2.0)</text>',
    ]

    # Outer rings: M_504 = 21x24, G_168 = |PSL(2,7)|, Horizon N = 287
    s.append(f'<circle cx="{cx}" cy="{cy}" r="165" fill="none" stroke="#30363d" stroke-width="1.5" stroke-dasharray="6,4"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="132" fill="none" stroke="#3fb950" stroke-width="1.5" opacity="0.8"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="#58a6ff" stroke-width="1.4" opacity="0.8"/>')

    # 3 PSL(2,7) triality sectors (3 x 168 = 504)
    for k in range(3):
        a = 2.0 * math.pi * k / 3.0 - math.pi / 2.0
        x2, y2 = cx + 165.0 * math.cos(a), cy + 165.0 * math.sin(a)
        s.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#d2a8ff" stroke-width="1.1" stroke-dasharray="3,3" opacity="0.7"/>')

    # 72-turn golden spiral (7 x 72 = 504)
    pts = []
    for i in range(1440):
        t = 72.0 * 2.0 * math.pi * i / 1440.0
        r = 18.0 + 114.0 * (i / 1440.0)
        pts.append(f"{cx + r * math.cos(t):.1f},{cy + r * math.sin(t):.1f}")
    s.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#79c0ff" stroke-width="0.95" opacity="0.75"/>')

    # 7 Z_7 Omega gates
    for j in range(7):
        a = 2.0 * math.pi * j / 7.0 - math.pi / 2.0
        gx, gy = cx + 96.0 * math.cos(a), cy + 96.0 * math.sin(a)
        s.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.5" fill="#ffa657"/>')
        lx, ly = cx + 111.0 * math.cos(a), cy + 111.0 * math.sin(a) + 3.0
        s.append(f'<text x="{lx:.1f}" y="{ly:.1f}" fill="#ffa657" font-size="9" text-anchor="middle">j={j}</text>')

    # Center Omega = 0/0 core
    s.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#0d1117" stroke="#ff7b72" stroke-width="2"/>')
    s.append(f'<text x="{cx}" y="{cy+4}" fill="#ff7b72" font-size="11" font-weight="bold" text-anchor="middle">&Omega;=0/0</text>')
    s.append(f'<text x="{cx}" y="412" fill="#8b949e" font-size="10" text-anchor="middle">72 Turns x Z_7 = 504 | 3 x G_168 | Horizon N = 72x4 - 1 = 287</text>')

    # Right panel: Unified Invariant Equations & 6-Repo Map
    rx = 515
    blocks = [
        ("#ff7b72", "1. SINGULARITY & CHOICE GATE (!i / nabla)"),
        ("#c9d1d9", "   i(7) = Omega = 0/0  |  |det M| = 1 (Unimodular Shift)"),
        ("#58a6ff", "2. UNIFIED 504-TICK RESONATOR"),
        ("#c9d1d9", "   M_504 = 21 x 24 = 3 x |PSL(2,7)| = 7 x 72"),
        ("#3fb950", "3. CLOSED ENERGY-GRAVITY & ENTROPY FLOW"),
        ("#c9d1d9", "   E_field + E_grav = 0  |  mc^2 !i hv (168 Hz)"),
        ("#c9d1d9", "   Lambda ~ F_287^(-2) ~ 1.44e-120 | S_grid = 274.6 nat"),
        ("#d2a8ff", "4. x86-64 HARDWARE & 6-REPO ECOSYSTEM"),
        ("#c9d1d9", "   64B L1 kernel_state | Branchless op_i (no jmp)"),
        ("#8b949e", "   Universe | Mechanics | mc2-hv | Thermo | Info | Phil"),
    ]
    y = 78
    for col, txt in blocks:
        weight = "bold" if txt[0].isdigit() else "normal"
        s.append(f'<text x="{rx}" y="{y}" fill="{col}" font-size="11.5" font-weight="{weight}">{txt}</text>')
        y += 32 if txt[0].isdigit() else 26

    s.append('</svg>')
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(s))
    print(f"[CONTOUR SVG] Generated unified diagram: {out_path}")

if __name__ == "__main__":
    build_svg()
