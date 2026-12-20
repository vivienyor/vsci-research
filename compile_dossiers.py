import os
import re
import math
import yaml

DATASET_DIR = os.path.join("content", "dataset")

def get_tier_en(score):
    if score >= 0.85:
        return "CORE OF POWER (0.85–1.00)"
    elif score >= 0.70:
        return "SOVEREIGN CONTOUR (0.70–0.84)"
    elif score >= 0.55:
        return "DEPENDENT (0.55–0.69)"
    elif score >= 0.40:
        return "SEMI-SOVEREIGN (0.40–0.54)"
    else:
        return "PROTECTORATE / DEPENDENT ZONE (0.00–0.39)"

def build_inline_svg(actor_name, v, s, c, i, score):
    values = [v, s, c, i]
    labels = [
        f"V (Volatility): {v:.2f}",
        f"S (Stack): {s:.2f}",
        f"C (Cyber Potential): {c:.2f}",
        f"I (Infrastructure): {i:.2f}"
    ]

    cx, cy = 270, 215
    max_r = 135
    angles = [-math.pi / 2, 0, math.pi / 2, math.pi]

    svg = [
        f'<div style="margin: 1.5rem 0;">',
        f'<svg xmlns="http://w3.org" viewBox="0 0 540 430" width="100%" style="max-width: 540px; font-family: sans-serif; background: transparent;">',
        f'<text x="{cx}" y="25" text-anchor="middle" font-size="15" font-weight="bold" fill="currentColor">{actor_name} — VSCI Vector Profile</text>',
        f'<text x="{cx}" y="45" text-anchor="middle" font-size="12" fill="currentColor" opacity="0.75">Composite Score S_VSCI = {score:.3f} • {get_tier_en(score)}</text>'
    ]

    for level in [0.2, 0.4, 0.6, 0.8, 1.0]:
        r = max_r * level
        svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#999999" stroke-opacity="0.4" stroke-width="1" stroke-dasharray="3,3"/>')
        svg.append(f'<text x="{cx + 4}" y="{cy - r - 2}" font-size="9" fill="#888888">{level:.1f}</text>')

    pts = []
    for idx, ang in enumerate(angles):
        x_end = cx + max_r * math.cos(ang)
        y_end = cy + max_r * math.sin(ang)
        svg.append(f'<line x1="{cx}" y1="{cy}" x2="{x_end}" y2="{y_end}" stroke="#999999" stroke-opacity="0.5" stroke-width="1"/>')

        r_val = max_r * min(max(values[idx], 0.0), 1.0)
        px = cx + r_val * math.cos(ang)
        py = cy + r_val * math.sin(ang)
        pts.append(f"{px:.1f},{py:.1f}")

        if idx == 0:
            tx, ty, anchor = cx, cy - max_r - 12, "middle"
        elif idx == 1:
            tx, ty, anchor = cx + max_r + 10, cy + 4, "start"
        elif idx == 2:
            tx, ty, anchor = cx, cy + max_r + 20, "middle"
        else:
            tx, ty, anchor = cx - max_r - 10, cy + 4, "end"

        svg.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}" font-size="11" font-weight="600" fill="currentColor">{labels[idx]}</text>')

    points_str = " ".join(pts)
    svg.append(f'<polygon points="{points_str}" fill="rgba(54, 162, 235, 0.25)" stroke="rgba(54, 162, 235, 1)" stroke-width="2.5"/>')

    for pt in pts:
        x_p, y_p = pt.split(",")
        svg.append(f'<circle cx="{x_p}" cy="{y_p}" r="4" fill="rgba(54, 162, 235, 1)"/>')

    svg.append('</svg>')
    svg.append('</div>')
    return "\n".join(svg)

def format_list(val):
    if not val:
        return "None"
    if isinstance(val, list):
        return ", ".join(str(x) for x in val) if val else "None"
    return str(val)

def process_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    fm_match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)\$", content, re.DOTALL)
    if not fm_match:
        return

    fm_raw, body = fm_match.group(1), fm_match.group(2)
    try:
        meta = yaml.safe_load(fm_raw) or {}
    except Exception:
        return

    # Поддержка 2 форматов: 1) Obsidian (v_vector) и 2) Старые досье (vectors.v_volatility)
    vectors_dict = meta.get("vectors") if isinstance(meta.get("vectors"), dict) else {}

    if "v_vector" in meta:
        v_raw = float(meta.get("v_vector", 0))
        s = float(meta.get("s_vector", 0))
        c = float(meta.get("c_vector", 0))
        i = float(meta.get("i_vector", 0))
    elif "v_volatility" in vectors_dict:
        v_raw = float(vectors_dict.get("v_volatility", 0))
        s = float(vectors_dict.get("s_stack", 0))
        c = float(vectors_dict.get("c_cyber", 0))
        i = float(vectors_dict.get("i_infrastructure", 0))
    else:
        return

    v_eff = 1.0 - v_raw
    total = float(meta["vsci_score"]) if "vsci_score" in meta else ((0.15 * v_eff) + (0.30 * s) + (0.25 * c) + (0.30 * i))
    tier = get_tier_en(total)

    base_name = os.path.splitext(os.path.basename(filepath))[0]
    actor_name = meta.get("actor") or meta.get("country") or meta.get("title") or base_name
    svg_html = build_inline_svg(actor_name, v_raw, s, c, i, total)

    # Сценарий 1: Карточка из Obsidian с блоком dataviewjs
    if "```dataviewjs" in body:
        table_md = (
            "| Vector | Raw Value | Effective Weight | VSCI Contribution |\n"
            "| :--- | :---: | :---: | :---: |\n"
            f"| **V (Volatility)** | `{v_raw:.2f}` | 15% *(as 1−V = {v_eff:.2f})* | `{(0.15 * v_eff):.4f}` |\n"
            f"| **S (Stack)** | `{s:.2f}` | 30% | `{(0.30 * s):.4f}` |\n"
            f"| **C (Cyber Potential)** | `{c:.2f}` | 25% | `{(0.25 * c):.4f}` |\n"
            f"| **I (Infrastructure)** | `{i:.2f}` | 30% | `{(0.30 * i):.4f}` |\n"
            f"| **COMPOSITE VSCI SCORE** | **`{total:.3f}`** | **100%** | **{tier}** |\n\n"
            f"{svg_html}"
        )
        body = re.sub(r"```dataviewjs.*?```", table_md, body, flags=re.DOTALL)

        replacements = {
            r"`=\s*this\.file\.name\s*`": str(actor_name),
            r"`=\s*this\.v_vector\s*`": f"{v_raw:.2f}",
            r"\[=\s*this\.v_vector\s*\]": f"[{v_raw:.2f}]",
            r"\[=\s*this\.s_vector\s*\]": f"[{s:.2f}]",
            r"\[=\s*this\.c_vector\s*\]": f"[{c:.2f}]",
            r"\[=\s*this\.i_vector\s*\]": f"[{i:.2f}]",
            r"`=\s*this\.vsci_influences_on\s*`": format_list(meta.get("vsci_influences_on")),
            r"`=\s*this\.vsci_dependent_on\s*`": format_list(meta.get("vsci_dependent_on")),
            r"`=\s*this\.vsci_competes_with\s*`": format_list(meta.get("vsci_competes_with")),
            r"`=\s*this\.vsci_cooperates_with\s*`": format_list(meta.get("vsci_cooperates_with")),
            r"`=\s*this\.vsci_role\s*`": str(meta.get("vsci_role", "")),
        }
        for pattern, val in replacements.items():
            body = re.sub(pattern, val, body)

    # Сценарий 2: Старое досье (таблица уже есть, добавляем радар SVG сразу после неё)
    elif "<svg" not in body:
        table_end = re.search(r"(\|.*TOTAL VSCI INDEX.*\|.*\n)", body, re.IGNORECASE)
        if table_end:
            pos = table_end.end()
            body = body[:pos] + "\n" + svg_html + "\n" + body[pos:]
        else:
            body = svg_html + "\n\n" + body

    if "title:" not in fm_raw:
        fm_raw = f'title: "{actor_name} — Sovereignty Audit ({meta.get("horizon", "2026–2056")})"\n' + fm_raw

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"---\n{fm_raw}\n---\n{body}")

def run():
    if not os.path.exists(DATASET_DIR):
        return
    for root, _, files in os.walk(DATASET_DIR):
        for file in files:
            if file.endswith(".md") and file.lower() != "index.md":
                process_file(os.path.join(root, file))
    print("Compiled all VSCI dossiers (both Obsidian and legacy formats) with SVG radars.")

if __name__ == "__main__":
    run()
