#!/usr/bin/env python3
"""Build docs/data.json for the skill-management site from REGISTRY.md + CATEGORIES.md.

Run after every registry change:
    python3 tools/build_site_data.py
The site (docs/index.html) first tries to fetch the live REGISTRY.md and
CATEGORIES.md from raw.githubusercontent (works when the repo is public, so new
skills appear immediately), and falls back to this generated data.json.
"""
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def parse_registry(text):
    items, section = [], None
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section not in ("نامزدها", "ردشده‌ها") or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0] in ("مخزن", "---") or set(cells[0]) <= {"-", " "}:
            continue
        name_cell, desc, source, date = cells[0], cells[1], cells[2], cells[3]
        url_m = re.search(r"https?://\S+", name_cell)
        url = url_m.group(0) if url_m else ""
        name = name_cell.replace(url, "").strip(" —-") if url else name_cell
        if url.startswith("https://github.com/"):
            name = url.removeprefix("https://github.com/")
        cat_m = re.match(r"\[([^\]]+)\]\s*", desc)
        category = cat_m.group(1) if cat_m else "بدون دسته"
        if cat_m:
            desc = desc[cat_m.end():]
        items.append({
            "name": name, "url": url, "desc": desc, "source": source,
            "date": date, "category": category,
            "status": "candidate" if section == "نامزدها" else "rejected",
        })
    return items

def parse_categories(text):
    items, category, health = [], None, {"always": [], "overlaps": [], "gaps": []}
    mode = None
    for line in text.splitlines():
        if line.startswith("### "):
            category = re.split(r"\s+—\s+", line[4:].strip())[0]
            mode = None
            continue
        if line.startswith("## "):
            head = line[3:].strip()
            mode = ("always" if "همیشه‌حاضر" in head else
                    "overlaps" if "هم‌پوشانی" in head else
                    "gaps" if "خلأ" in head else None)
            category = None
            continue
        if category and line.startswith("- نصب‌شده:"):
            for name in re.findall(r"`([^`]+)`", line):
                items.append({"name": name, "category": category, "status": "installed",
                              "desc": "", "url": "", "source": "", "date": ""})
        elif category and line.startswith("- فقط ذخیره‌شده"):
            for name in re.findall(r"`([^`]+)`", line):
                if name == "هیچ‌کدام":
                    continue
                items.append({"name": name, "category": category, "status": "saved",
                              "desc": "", "url": "", "source": "", "date": ""})
        elif mode == "always" and "include_in_prompt" in line:
            health["always"] = re.findall(r"`([a-z_]+)`", line)
        elif mode in ("overlaps", "gaps") and re.match(r"^(-|\d+\.)\s+", line):
            health[mode].append(re.sub(r"^(-|\d+\.)\s+", "", line).strip())
    return items, health

def enrich_descriptions(items):
    """Fill installed-skill descriptions from local skill.yaml when available."""
    base = Path.home() / "workspace" / "custom-skills"
    for it in items:
        if it["status"] != "installed":
            continue
        f = base / it["name"].split(" ")[0] / "skill.yaml"
        if f.exists():
            m = re.search(r'^description:\s*"(.*)"\s*$', f.read_text(encoding="utf-8"), re.M)
            if m:
                it["desc"] = m.group(1)
    return items

def main():
    reg = (ROOT / "REGISTRY.md").read_text(encoding="utf-8")
    cat = (ROOT / "CATEGORIES.md").read_text(encoding="utf-8")
    skills, health = parse_categories(cat)
    items = enrich_descriptions(skills) + parse_registry(reg)
    counts = {}
    for it in items:
        counts[it["status"]] = counts.get(it["status"], 0) + 1
    data = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "counts": counts, "health": health, "items": items,
    }
    out = ROOT / "docs" / "data.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", out, counts)
    expected = {"installed": 27, "saved": 17, "candidate": 180, "rejected": 33}
    if counts != expected:
        print("note: counts differ from 2026-12-29 baseline", expected, file=sys.stderr)

if __name__ == "__main__":
    main()
