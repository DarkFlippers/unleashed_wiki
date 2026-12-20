#!/usr/bin/env python3
"""
Prepare compact per-app usage briefs (scripts/pack-apps/usage-briefs.json)
combining raw-apps.json, descriptions.en.json, and usage-signals.json so
clean, factual "How to use" guides can be authored and verified per app.
"""
import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parent
RAW = json.loads((DIR / "raw-apps.json").read_text(encoding="utf-8"))
DESCS = json.loads((DIR / "descriptions.en.json").read_text(encoding="utf-8"))
SIG = json.loads((DIR / "usage-signals.json").read_text(encoding="utf-8"))

USEFUL_HEADINGS = re.compile(
    r"^(usage|how to use|controls|wiring|pinout|pinouts|connections|hardware|setup|getting started|features|keys|buttons|instructions|configuration|config|files|sd card|supported|modes|quick start|guide|notes)",
    re.I,
)
SKIP_HEADINGS = re.compile(
    r"^(build|building|compile|compiling|license|credits|thanks|changelog|todo|roadmap|contributing|disclaimer|acknowledg|screenshots|gallery|demo|author|donate|support me)",
    re.I,
)


def extract_readme_useful(md: str) -> str:
    if not md:
        return ""
    lines = md.splitlines()
    sections = []
    cur_head = ""
    cur_body = []
    for line in lines:
        m = re.match(r"^#{1,4}\s+(.+)$", line.strip())
        if m:
            if cur_body:
                sections.append((cur_head, "\n".join(cur_body).strip()))
            cur_head = re.sub(r"[*_`]", "", m.group(1)).strip()
            cur_body = []
        else:
            cur_body.append(line)
    if cur_body:
        sections.append((cur_head, "\n".join(cur_body).strip()))

    picked = []
    for head, body in sections:
        if not body:
            continue
        if head and SKIP_HEADINGS.match(head):
            continue
        if head and USEFUL_HEADINGS.match(head):
            picked.append(f"[{head}] {clean_md(body)}")
        elif not head and not picked:
            picked.append(clean_md(body))
    if not picked:
        for head, body in sections[:3]:
            if head and SKIP_HEADINGS.match(head):
                continue
            cleaned = clean_md(body)
            if len(cleaned) >= 25:
                picked.append((f"[{head}] " if head else "") + cleaned)
    return " | ".join(picked)[:1100]


def clean_md(text: str) -> str:
    # Strip images, badges, HTML tags, code fences
    s = re.sub(r"```[\s\S]*?```", " ", text)
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"https?://\S+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_paths(paths: list[str], appid: str) -> list[str]:
    out = []
    for p in paths:
        # Normalize APP_DATA_PATH("x") -> /ext/apps_data/<appid>/x, EXT_PATH("x") -> /ext/x
        m = re.match(r'^APP_DATA_PATH\("([^"]+)"\)$', p)
        if m:
            sub = m.group(1).lstrip("/")
            if "%s" in sub or sub.endswith(".tmp") or "cache" in sub:
                continue
            out.append(f"/ext/apps_data/{appid}/{sub}")
            continue
        m = re.match(r'^EXT_PATH\("([^"]+)"\)$', p)
        if m:
            sub = m.group(1).lstrip("/")
            if "%s" in sub or sub.endswith(".tmp"):
                continue
            out.append(f"/ext/{sub}")
            continue
        if "%s" not in p and not p.endswith(".tmp"):
            out.append(p)
    # Deduplicate preserving order
    seen = set()
    res = []
    for x in out:
        if x not in seen:
            seen.add(x)
            res.append(x)
    return res[:5]


def main():
    briefs = []
    for a in RAW:
        appid = a["appid"]
        s = SIG.get(appid, {})
        d = DESCS.get(appid, {})
        briefs.append({
            "appid": appid,
            "name": a["name"],
            "pack": a["pack"],
            "cat": a["category"],
            "sub": a["subcategory"],
            "desc": d.get("desc", ""),
            "notes": d.get("notes", ""),
            "menus": s.get("menus", [])[:12],
            "paths": clean_paths(s.get("paths", []), appid),
            "exts": s.get("exts", [])[:6],
            "buses": s.get("buses", []),
            "pins": s.get("pins", [])[:8],
            "help": [clean_md(h)[:300] for h in s.get("help", [])[:2]],
            "readme": extract_readme_useful(s.get("readme", "")),
        })

    (DIR / "usage-briefs.json").write_text(
        json.dumps(briefs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    with_readme = sum(1 for b in briefs if b["readme"])
    with_hw = sum(1 for b in briefs if b["buses"] or b["pins"])
    with_paths = sum(1 for b in briefs if b["paths"] or b["exts"])
    with_menus = sum(1 for b in briefs if b["menus"])
    print(f"Wrote usage-briefs.json ({len(briefs)} apps): readme={with_readme}, hw={with_hw}, paths={with_paths}, menus={with_menus}")


if __name__ == "__main__":
    main()
