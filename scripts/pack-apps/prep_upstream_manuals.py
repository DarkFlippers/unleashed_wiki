#!/usr/bin/env python3
"""
Pre-filter fetched upstream READMEs (.upstream_readmes.json) to strip compile/build/fork/install
noise and split genuinely rich manuals into 4 chunks for distillation.
"""
import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parent
RAW_APPS = {a["appid"]: a for a in json.loads((DIR / "raw-apps.json").read_text(encoding="utf-8"))}
CUR_USAGE = json.loads((DIR / "i18n/usage.en.json").read_text(encoding="utf-8"))
UPSTREAM = json.loads((DIR / ".upstream_readmes.json").read_text(encoding="utf-8"))

SKIP_HEADING = re.compile(
    r"^(build|building|compile|compiling|compilation|install|installation|installing|how to install|"
    r"how to build|firmware|compatibility|supported firmware|prerequisites.*build|development|dev|"
    r"contributing|contribution|license|credits|acknowledg|thanks|changelog|history|releases|"
    r"todo|roadmap|planned|screenshots?|gallery|demo|videos?|donate|support|sponsor|disclaimer|"
    r"legal|author|contact|links|references|troubleshooting.*build|table of contents)",
    re.I,
)

NOISE_LINE = re.compile(
    r"(\bufbt\b|\./fbt\b|\bfbt\b|git clone|cmake|meson|docker|momentum|xtreme|roguemaster|darkflippers|"
    r"lab\.flipper\.net|flipper lab|official catalog|shields\.io|buymeacoffee|ko-fi|patreon|"
    r"star this repo|pull request|mit license|gpl|apache license|copy the \.fap|download the \.fap)",
    re.I,
)


def strip_noise(md: str) -> str:
    # Remove HTML comments, badges, image tags, code fences that look like build commands
    s = re.sub(r"<!--[\s\S]*?-->", "", md)
    lines = s.splitlines()
    sections = []
    cur_head = ""
    cur_lines = []
    in_code = False
    code_buf = []

    def flush_section():
        if not cur_lines:
            return
        if cur_head and SKIP_HEADING.match(cur_head):
            return
        kept = []
        for ln in cur_lines:
            t = ln.strip()
            if not t:
                continue
            if t.startswith(("![", "[![", "<img", "<p ", "</p>", "<div", "</div>", "<a ", "</a>", "---", "***")):
                continue
            if NOISE_LINE.search(t):
                continue
            # Clean markdown links -> keep text
            t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
            t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
            t = re.sub(r"<[^>]+>", " ", t)
            t = re.sub(r"\s+", " ", t).strip()
            if len(t) >= 6:
                kept.append(t)
        if kept:
            body = " ".join(kept)
            if len(body) >= 30:
                sections.append((cur_head, body[:1200]))

    for line in lines:
        st = line.strip()
        if st.startswith("```"):
            if in_code:
                # Keep short non-shell code blocks (e.g. wiring diagrams or file format examples)
                block = "\n".join(code_buf)
                if len(block) <= 450 and not NOISE_LINE.search(block) and not re.search(r"\b(git |cd |npm |pip |python |make |gcc |clang )\b", block):
                    cur_lines.append(" ".join(x.strip() for x in code_buf if x.strip()))
                code_buf = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_buf.append(line)
            continue
        m = re.match(r"^#{1,4}\s+(.+)$", st)
        if m:
            flush_section()
            cur_head = re.sub(r"[*_`#:]", "", m.group(1)).strip()
            # Remove leading emojis
            cur_head = re.sub(r"^[^\w\[]+", "", cur_head).strip()
            cur_lines = []
        else:
            cur_lines.append(line)
    flush_section()

    # Combine sections up to 2000 chars
    parts = []
    total = 0
    for h, b in sections:
        chunk = f"[{h}] {b}" if h else b
        if total + len(chunk) > 2000:
            rem = 2000 - total
            if rem > 120:
                parts.append(chunk[:rem])
            break
        parts.append(chunk)
        total += len(chunk) + 3
    return " | ".join(parts)


def main():
    candidates = []
    sources_map = {}

    for appid, info in sorted(UPSTREAM.items()):
        if appid not in RAW_APPS:
            continue
        cleaned = strip_noise(info["text"])
        # Require substantial useful manual text (>= 160 chars)
        if len(cleaned) < 160:
            continue
        a = RAW_APPS[appid]
        candidates.append({
            "appid": appid,
            "name": a["name"],
            "cat": a["category"],
            "sub": a["subcategory"],
            "repoUrl": info["repoUrl"],
            "current": CUR_USAGE.get(appid, []),
            "manual": cleaned,
        })
        sources_map[appid] = info["repoUrl"]

    (DIR / "upstream-sources.json").write_text(
        json.dumps(sources_map, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"Qualified upstream manuals: {len(candidates)}/{len(UPSTREAM)} fetched ({len(RAW_APPS)} total apps)")

    step = (len(candidates) + 3) // 4
    for i in range(4):
        chunk = candidates[i * step : (i + 1) * step]
        p = DIR / f".manual-chunk-{i+1}.json"
        p.write_text(json.dumps(chunk, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  chunk {i+1}: {len(chunk)} apps ({p.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
