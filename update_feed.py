import os
import re
from datetime import datetime

CONTENT_DIR = "content"
PUB_DIR = os.path.join(CONTENT_DIR, "publications")
DATASET_DIR = os.path.join(CONTENT_DIR, "dataset")

INDEX_FILE = os.path.join(CONTENT_DIR, "index.md")
DATASET_INDEX_FILE = os.path.join(DATASET_DIR, "index.md")

FILENAME_PATTERN = re.compile(r"^(en|ru|fr|es)_(\d{2}-\d{2}-\d{4})_(.+)\.md$", re.IGNORECASE)

FOLDER_TITLES = {
    "states": "Sovereign States",
    "countries": "Sovereign States",
    "blocs": "Supranational Blocs & Alliances",
    "alliances": "Supranational Blocs & Alliances",
    "corporations": "Corporations & Infrastructure Monopolies",
    "companies": "Corporations & Infrastructure Monopolies",
    "actors": "Strategic Actors & Key Personalities",
    "people": "Strategic Actors & Key Personalities",
}

def extract_title(filepath, fallback):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    match = re.search(r"^---\s*.*?^title:\s*[\"']?(.*?)[\"']?\s*$.*?^---", text, re.MULTILINE | re.DOTALL)
    if match:
        return match.group(1).strip()
    return fallback

def build_main_index():
    os.makedirs(PUB_DIR, exist_ok=True)
    articles = []

    for filename in os.listdir(PUB_DIR):
        match = FILENAME_PATTERN.match(filename)
        if not match:
            continue

        lang = match.group(1).lower()
        date_str = match.group(2)
        slug = match.group(3)
        filepath = os.path.join(PUB_DIR, filename)

        try:
            date_obj = datetime.strptime(date_str, "%d-%m-%Y")
        except ValueError:
            continue

        title = extract_title(filepath, slug.replace("-", " "))
        url = f"./publications/{filename[:-3]}"

        articles.append({
            "date_obj": date_obj,
            "date_str": date_str,
            "lang": lang,
            "title": title,
            "url": url
        })

    articles.sort(key=lambda x: x["date_obj"], reverse=True)

    counts = {"en": 0, "ru": 0, "fr": 0, "es": 0}
    for a in articles:
        if a["lang"] in counts:
            counts[a["lang"]] += 1

    if not articles:
        feed_html = '<p><em>No publications yet. Add files to <code>content/publications/</code>.</em></p>'
    else:
        items = []
        for art in articles:
            lang_upper = art["lang"].upper()
            items.append(
                f'    <li class="pub-item lang-{art["lang"]}" style="margin-bottom: 10px; list-style: none;">'
                f'<span style="font-family: monospace; opacity: 0.75;">{art["date_str"]}</span> &nbsp;|&nbsp; '
                f'<strong style="font-size: 0.85em; padding: 2px 6px; border: 1px solid currentColor; border-radius: 4px;">{lang_upper}</strong> &nbsp;|&nbsp; '
                f'<a href="{art["url"]}" class="internal">{art["title"]}</a>'
                f'</li>'
            )
        feed_html = '  <ul id="pub-list" style="padding-left: 0; margin-top: 15px;">\n' + "\n".join(items) + '\n  </ul>'

    content = f"""---
title: Published Analyses & Chronological Papers
---

**Navigation:** [Publications](index) | [Tables v4.0](./dataset/states/en_24-12-2026_vsci-v4-categorized-tables) | [Dataset](dataset/index) | [Paper v4.0](./publications/en_22-12-2026_vsci-v4-regime-calibration) | [Methodology v.3.0](methodology) | [About Laboratory](about)

---

**Vivien Yor** — independent geopolitical analyst and expert on global economics, international relations, and technological development.

**Release v4.0:** [Working Paper - Zenodo (10.5281/zenodo.25518446)](https://doi.org/10.5281/zenodo.25518446) · [71 EN Actor Profiles - Figshare (10.6084/m9.figshare.35489518)](https://doi.org/10.6084/m9.figshare.35489518) · [Baseline v1.0 - Zenodo (10.5281/zenodo.24552085)](https://doi.org/10.5281/zenodo.24552085) · **License:** CC BY 4.0

### Published Analyses & Chronological Papers
*Chronological analytical notes & completed papers — **VSCI-laboratory***

<div class="vsci-filter-box">
  <input type="radio" name="vsci-lang" id="flt-all" checked>
  <label for="flt-all">All ({len(articles)})</label>

  <input type="radio" name="vsci-lang" id="flt-en">
  <label for="flt-en">EN ({counts['en']})</label>

  <input type="radio" name="vsci-lang" id="flt-ru">
  <label for="flt-ru">RU ({counts['ru']})</label>

  <input type="radio" name="vsci-lang" id="flt-fr">
  <label for="flt-fr">FR ({counts['fr']})</label>

  <input type="radio" name="vsci-lang" id="flt-es">
  <label for="flt-es">ES ({counts['es']})</label>

{feed_html}
</div>
"""

    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Updated main index.md with {len(articles)} articles.")

def build_dataset_index():
    os.makedirs(DATASET_DIR, exist_ok=True)
    subfolders = sorted([
        d for d in os.listdir(DATASET_DIR)
        if os.path.isdir(os.path.join(DATASET_DIR, d))
        and not d.startswith(".")
        and d.lower() != "assets"
    ])

    sections_md = []
    total_profiles = 0

    for folder in subfolders:
        folder_path = os.path.join(DATASET_DIR, folder)
        display_title = FOLDER_TITLES.get(folder.lower(), folder.replace("-", " ").title())
        profiles = []

        for filename in os.listdir(folder_path):
            if not filename.endswith(".md") or filename.lower() in ("index.md", "en_24-12-2026_vsci-v4-categorized-tables.md"):
                continue

            filepath = os.path.join(folder_path, filename)
            match = FILENAME_PATTERN.match(filename)

            if match:
                date_str = match.group(2)
                slug = match.group(3)
                try:
                    date_obj = datetime.strptime(date_str, "%d-%m-%Y")
                except ValueError:
                    date_obj = datetime.min
            else:
                date_str = "—"
                slug = filename[:-3]
                date_obj = datetime.min

            title = extract_title(filepath, slug.replace("-", " ").title())
            note_slug = filename[:-3]
            profiles.append({
                "date_obj": date_obj,
                "date_str": date_str,
                "title": title,
                "link": f"[{title}](./{folder}/{note_slug})"
            })

        profiles.sort(key=lambda x: (x["date_obj"], x["title"]), reverse=True)
        total_profiles += len(profiles)

        sections_md.append(f"### {display_title} ({len(profiles)})\n")
        if not profiles:
            sections_md.append("*No profiles added to this category yet.*\n")
        else:
            sections_md.append("| Updated | Profile / Dossier |")
            sections_md.append("| :--- | :--- |")
            for p in profiles:
                sections_md.append(f"| `{p['date_str']}` | {p['link']} |")
            sections_md.append("")

    body_text = "\n".join(sections_md) if sections_md else "*No categories found in `content/dataset/`.*"

    dataset_content = f"""---
title: VSCI Dataset & Actor Profiles
---

**Navigation:** [Publications](../index) | [Tables v4.0](./states/en_24-12-2026_vsci-v4-categorized-tables) | [Dataset](index) | [Paper v4.0](../publications/en_22-12-2026_vsci-v4-regime-calibration) | [Methodology v.3.0](../methodology) | [About Laboratory](../about)

---

Structured quantitative dossiers, sovereignty audits, and empirical datasets evaluated under the **VSCI (Vivien's Sovereign Capability Index)** framework. Total indexed profiles: **{total_profiles}**.

**Summary Tables (v4.0):** [VSCI v4.0 Dataset - Categorized Actor Tables (states, blocs, corporations, individuals)](./states/en_24-12-2026_vsci-v4-categorized-tables)

{body_text}
"""

    with open(DATASET_INDEX_FILE, "w", encoding="utf-8") as f:
        f.write(dataset_content)

    print(f"Updated dataset/index.md with {total_profiles} profiles across {len(subfolders)} folders.")

if __name__ == "__main__":
    build_main_index()
    build_dataset_index()
