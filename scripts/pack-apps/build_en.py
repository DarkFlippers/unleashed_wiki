#!/usr/bin/env python3
"""
Build clean English descriptions and notes (scripts/pack-apps/descriptions.en.json)
from raw-apps.json + curated_en.json.
"""
import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parent
RAW = json.loads((DIR / "raw-apps.json").read_text(encoding="utf-8"))
CURATED = json.loads((DIR / "curated_en.json").read_text(encoding="utf-8"))


def clean_md(text: str) -> str:
    if not text:
        return ""
    s = text.replace("<br>", " ").replace("<br/>", " ")
    # Remove markdown links -> keep link text
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    # Remove raw URLs
    s = re.sub(r"https?://\S+", "", s)
    # Strip backticks/bold artifacts lightly
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"\s+", " ", s).strip()
    # Trim trailing dangling punctuation like "Watch video at" or "()"
    s = re.sub(r"\(\s*\)", "", s)
    s = re.sub(r"\s*Watch video at\s*\.?$", ".", s, flags=re.I)
    s = re.sub(r"\s*Written by\s+@\S+\s*\(\s*$", "", s, flags=re.I)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def is_junk_remark(remark: str) -> bool:
    low = remark.lower().strip()
    if not low or len(low) < 10:
        return True
    junk = (
        "read more details in original repo",
        "check out original repo",
        "follow link to download",
        "read more details in",
    )
    return any(low == j or low.startswith(j) for j in junk)


def main():
    out = {}
    short_list = []

    for a in RAW:
        appid = a["appid"]
        fam_desc = clean_md(a.get("fap_description", ""))
        if fam_desc.startswith("@"):
            fam_desc = ""
        snippet = clean_md(a.get("readme_snippet", ""))
        remark = clean_md(a.get("readme_remark", ""))

        if appid in CURATED:
            desc = CURATED[appid]
        else:
            # Prefer fap_description if meaningful (>=25 chars), else snippet, else non-junk remark, else shorter fap_description
            if len(fam_desc) >= 25:
                desc = fam_desc
            elif len(snippet) >= 25 and not snippet.lower().startswith(("version:", "english version", "github |", "get the latest")):
                desc = snippet
            elif not is_junk_remark(remark) and len(remark) >= 20:
                desc = remark
            elif fam_desc:
                desc = fam_desc
            elif snippet:
                desc = snippet
            else:
                desc = f"{a['name']} application for Flipper Zero ({a['category']})."

        # Trim very long descriptions cleanly to ~260 chars at sentence/word boundary
        if len(desc) > 260:
            cut = desc[:255]
            m = re.search(r"^(.{80,}?[.!?])\s", cut)
            if m:
                desc = m.group(1)
            else:
                desc = cut.rsplit(" ", 1)[0].rstrip(",;:-") + "…"

        # Ensure sentence capitalization & ending punctuation
        if desc and desc[0].islower():
            desc = desc[0].upper() + desc[1:]
        if desc and desc[-1] not in ".!?…":
            desc += "."

        # Pack-specific notes (from ReadMe remark when distinct from desc and not junk)
        notes = ""
        if remark and not is_junk_remark(remark):
            if remark.lower()[:35] not in desc.lower():
                notes = remark
                if notes[-1] not in ".!?":
                    notes += "."

        out[appid] = {"desc": desc, "notes": notes}
        if len(desc) < 30:
            short_list.append((appid, a["name"], desc))

    (DIR / "descriptions.en.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Built descriptions.en.json for {len(out)} apps. Short (<30 chars): {len(short_list)}")
    for row in short_list:
        print("  SHORT:", row)


if __name__ == "__main__":
    main()
