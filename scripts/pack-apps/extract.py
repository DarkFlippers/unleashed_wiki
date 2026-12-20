#!/usr/bin/env python3
"""
Extract app metadata, icons, and local screenshots from unleashed-extra-pack
into scripts/pack-apps/raw-apps.json and docs/public/pack/{icons,screens}/.
"""
import ast
import json
import os
import re
import shutil
import struct
import sys
from pathlib import Path

PACK_REPO = Path(os.environ.get("PACK_REPO", "/Users/masterx/Documents/mxstudios/unleashed-extra-pack"))
WIKI_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent
ICONS_DIR = WIKI_ROOT / "docs/public/pack/icons"
SCREENS_DIR = WIKI_ROOT / "docs/public/pack/screens"

# Normalized category names matching Flipper /ext/apps/<Category>
CAT_ALIASES = {
    "sub-ghz": "Sub-GHz",
    "subghz": "Sub-GHz",
    "nfc": "NFC",
    "rfid": "RFID",
    "infrared": "Infrared",
    "ir": "Infrared",
    "ibutton": "iButton",
    "gpio": "GPIO",
    "bluetooth": "Bluetooth",
    "bt": "Bluetooth",
    "usb": "USB",
    "tools": "Tools",
    "media": "Media",
    "games": "Games",
    "misc": "Tools",
    "examples": "Tools",
}

CAT_SLUGS = {
    "Sub-GHz": "subghz",
    "NFC": "nfc",
    "RFID": "rfid",
    "Infrared": "infrared",
    "iButton": "ibutton",
    "GPIO": "gpio",
    "Bluetooth": "bluetooth",
    "USB": "usb",
    "Tools": "tools",
    "Media": "media",
    "Games": "games",
}

# Existing dedicated wiki pages for pack apps (optional cross-link)
WIKI_PAGE_LINKS = {
    "barcode_app": "/apps/barcode",
    "multi_converter": "/apps/multi-converter",
    "gpio_sentry_safe": "/apps/sentry-safe",
    "nearby_files": "/apps/nearby-files",
    "subbrute": "/subghz/bruteforce",
    "subghz_bruteforcer": "/subghz/bruteforce",
    "rfid_fuzzer": "/rfid/fuzzer",
    "fuzzer_rfid": "/rfid/fuzzer",
    "ibutton_fuzzer": "/ibutton/fuzzer",
    "fuzzer_ibtn": "/ibutton/fuzzer",
    "esp32_wifi_marauder": "/gpio/esp32",
    "wifi_marauder": "/gpio/esp32",
    "wifi_scanner": "/gpio/esp32",
    "esp8266_deauther": "/gpio/esp32",
    "camera_suite": "/gpio/esp32",
    "nrf24_mousejacker": "/gpio/nrf24",
    "mousejacker": "/gpio/nrf24",
    "nrf24_sniffer": "/gpio/nrf24",
    "nrf24scan": "/gpio/nrf24",
    "nrf24batch": "/gpio/nrf24",
    "gps_nmea": "/gpio/gps",
    "gps_nmea_uart": "/gpio/gps",
    "video_game_module_tool": "/gpio/video-game-module",
}


def norm_cat(raw: str) -> str:
    if not raw:
        return "Tools"
    key = raw.strip().lower().replace("_", "-")
    return CAT_ALIASES.get(key, raw.strip())


def parse_fam(fam_path: Path):
    """Parse all App(...) calls in an application.fam file using Python AST."""
    text = fam_path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(text, filename=str(fam_path))
    except SyntaxError:
        return []
    apps = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "App":
            data = {}
            for kw in node.keywords:
                if kw.arg is None:
                    continue
                val = kw.value
                if isinstance(val, ast.Constant):
                    data[kw.arg] = val.value
                elif isinstance(val, ast.Attribute):
                    # e.g. FlipperAppType.EXTERNAL
                    data[kw.arg] = val.attr
                elif isinstance(val, ast.List):
                    items = []
                    for elt in val.elts:
                        if isinstance(elt, ast.Constant):
                            items.append(elt.value)
                    data[kw.arg] = items
            apps.append(data)
    return apps


def parse_readme(readme_path: Path):
    """Parse ReadMe.md tables to map app names / catalog slugs / repo URLs / remarks."""
    rows = []
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    section = "base"
    for line in text.splitlines():
        if line.startswith("# Extra pack"):
            section = "extra"
            continue
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        if cells[0] in ("Name", "---") or cells[0].startswith("---"):
            continue
        # Official default table has 4 columns: Name | Category | Remark | Catalog
        # Community/Games/Extra tables have 5 columns: Name | Category | Author | Remark | Catalog
        if len(cells) == 4:
            name_raw, cat_raw, remark_raw, catalog_raw = cells
            author_raw = ""
        else:
            name_raw, cat_raw, author_raw, remark_raw, catalog_raw = cells[:5]

        name = re.sub(r"\*\*(.+?)\*\*", r"\1", name_raw).strip()
        # Extract catalog URL & badge
        cat_match = re.search(r"!\[([A-Za-z]+) Badge\]", cat_raw)
        badge_cat = cat_match.group(1) if cat_match else ""

        catalog_url = ""
        catalog_slug = ""
        catalog_badge = "none"
        m_url = re.search(r"\(https://lab\.flipper\.net/apps/([^)]+)\)", catalog_raw)
        if m_url:
            catalog_slug = m_url.group(1).strip()
            catalog_url = f"https://lab.flipper.net/apps/{catalog_slug}"
        if "Official Badge" in catalog_raw:
            catalog_badge = "official"
        elif "UFW Badge" in catalog_raw:
            catalog_badge = "ufw"
        elif "Author Badge" in catalog_raw:
            catalog_badge = "author"

        # Extract GitHub/source URL from author or remark
        repo_url = ""
        author_label = ""
        m_auth = re.search(r"\[([^\]]+)\]\((https?://[^)]+)\)", author_raw)
        if m_auth:
            author_label = re.sub(r"^by\s+", "", m_auth.group(1), flags=re.I).strip()
            repo_url = m_auth.group(2).strip()
        else:
            author_label = re.sub(r"^by\s+", "", author_raw, flags=re.I).strip()
            m_rem_url = re.search(r"\((https?://github\.com/[^)]+)\)", remark_raw)
            if m_rem_url:
                repo_url = m_rem_url.group(1).strip()

        # Clean remark markdown slightly while keeping useful text/links
        remark = remark_raw.strip()
        rows.append({
            "name": name,
            "section": section,
            "badge_cat": badge_cat,
            "author_raw": author_raw,
            "author_label": author_label,
            "repo_url": repo_url,
            "remark": remark,
            "catalog_url": catalog_url,
            "catalog_slug": catalog_slug,
            "catalog_badge": catalog_badge,
        })
    return rows


def load_subcategories(pack_repo: Path):
    """Map appid -> subcategory name from categories/<Cat>/<Subcat>.txt."""
    submap = {}
    cat_dir = pack_repo / "categories"
    if not cat_dir.exists():
        return submap
    for txt in cat_dir.rglob("*.txt"):
        subcat = txt.stem
        for line in txt.read_text(encoding="utf-8", errors="replace").splitlines():
            appid = line.strip()
            if appid and not appid.startswith("#"):
                submap[appid] = subcat
    return submap


def png_dims(path: Path):
    try:
        with open(path, "rb") as f:
            head = f.read(24)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", head[16:24])
    except Exception:
        pass
    return (0, 0)


def is_strict_qflipper_png(path: Path) -> bool:
    """Accept only genuine 2-color orange+black qFlipper screenshots (2:1 or 1:2, >=256px long edge)."""
    w, h = png_dims(path)
    if max(w, h) < 256 or min(w, h) < 128:
        return False
    ratio = max(w, h) / max(1, min(w, h))
    if abs(ratio - 2.0) >= 0.08:
        return False
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB")
        colors = im.getcolors(maxcolors=16)
        if not colors or len(colors) != 2:
            return False
        rgbs = [c[1] for c in colors]
        has_orange = any(r > 210 and 90 < g < 180 and b < 90 for r, g, b in rgbs)
        has_dark = any(r < 40 and g < 40 and b < 40 for r, g, b in rgbs)
        return has_orange and has_dark
    except ImportError:
        return True


def find_best_screenshot(app_dir: Path, icon_rel: str | None, icon_assets_rel: str | None):
    """Find best local qFlipper screenshot PNG inside an app directory."""
    candidates = []
    icon_assets_path = (app_dir / icon_assets_rel).resolve() if icon_assets_rel else None
    icon_path = (app_dir / icon_rel).resolve() if icon_rel else None

    for p in sorted(app_dir.rglob("*.png")):
        rp = p.resolve()
        if icon_path and rp == icon_path:
            continue
        if not is_strict_qflipper_png(p):
            continue
        w, h = png_dims(p)
        rel = str(p.relative_to(app_dir)).lower()
        # Skip icon_assets folders unless it's explicitly a screenshot
        in_icon_assets = icon_assets_path and (icon_assets_path in rp.parents or rp == icon_assets_path)
        if in_icon_assets and not any(k in rel for k in ("screen", "preview", "demo", "catalog")):
            continue
        # Score candidates: prefer .catalog / screenshots / 2:1 Flipper ratio
        score = 0
        if ".catalog" in rel or "screenshot" in rel or "screen" in rel or "preview" in rel or "gallery" in rel:
            score += 100
        ratio = max(w, h) / max(1, min(w, h))
        if abs(ratio - 2.0) < 0.08:
            score += 50  # Exact Flipper 128x64 / 512x256 / 256x512 aspect ratio
        elif 1.4 <= ratio <= 2.4:
            score += 20
        # Prefer standard qFlipper 512x256 or 1024x512 or 256x128 or 128x64
        if (w, h) in ((512, 256), (256, 512), (1024, 512), (512, 1024), (256, 128), (128, 64), (64, 128)):
            score += 40
        # Penalize things that look like game sprites, fonts, splash, logos, diagrams unless nothing else
        if any(k in rel for k in ("sprite", "font", "tile", "atlas", "sheet", "icon", "wiring", "schematic", "pinout")):
            score -= 80
        # Prefer numbered first screenshot (1.png, screenshot1.png, 01.png)
        if re.search(r"(?:^|[/_-])0?1\.png$", rel):
            score += 10
        candidates.append((score, rel, w, h, p))

    if not candidates:
        return None
    candidates.sort(key=lambda x: (-x[0], x[1]))
    best = candidates[0]
    if best[0] < 0:
        return None
    return best[4], best[2], best[3]


def extract_readme_snippet(app_dir: Path) -> str:
    """Extract a clean 1-2 sentence summary from local README.md or .catalog/README.md if present."""
    for name in (".catalog/README.md", "README.md", "readme.md", "ReadMe.md"):
        p = app_dir / name
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        lines = []
        in_code = False
        for raw in text.splitlines():
            s = raw.strip()
            if s.startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if not s:
                if lines:
                    break
                continue
            if (
                s.startswith("#")
                or s.startswith("![")
                or s.startswith("[![")
                or s.startswith("<")
                or s.startswith("|")
                or s.startswith("---")
                or s.startswith(">")
                or re.match(r"^[-*+]\s", s)
            ):
                if lines:
                    break
                continue
            lines.append(s)
            if len(" ".join(lines)) > 260:
                break
        snippet = " ".join(lines)
        snippet = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", snippet)
        snippet = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", snippet)
        snippet = re.sub(r"<[^>]+>", "", snippet)
        snippet = re.sub(r"\s+", " ", snippet).strip()
        if len(snippet) >= 20:
            return snippet[:320]
    return ""


def norm_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def match_readme_row(app, readme_rows):
    appid = app["appid"]
    name = app["name"]
    weburl = (app.get("fap_weburl") or "").lower().rstrip("/")
    folder = app["folder"]
    pack = app["pack"]

    # 1. Exact catalog slug match
    for r in readme_rows:
        if r["catalog_slug"] and r["catalog_slug"].lower() == appid.lower():
            return r
    # 2. Repo URL match (prefer same pack)
    if weburl:
        for r in readme_rows:
            ru = r["repo_url"].lower().rstrip("/")
            if ru and (ru == weburl or ru.startswith(weburl) or weburl.startswith(ru)):
                if r["section"] == pack:
                    return r
        for r in readme_rows:
            ru = r["repo_url"].lower().rstrip("/")
            if ru and (ru == weburl or ru.startswith(weburl) or weburl.startswith(ru)):
                return r
    # 3. Exact normalized name match (prefer same pack)
    nk = norm_key(name)
    for r in readme_rows:
        if norm_key(r["name"]) == nk and r["section"] == pack:
            return r
    for r in readme_rows:
        if norm_key(r["name"]) == nk:
            return r
    # 4. Partial name or folder match in same pack
    fk = norm_key(folder)
    ak = norm_key(appid)
    for r in readme_rows:
        if r["section"] != pack:
            continue
        rnk = norm_key(r["name"])
        if len(nk) >= 4 and (nk in rnk or rnk in nk):
            return r
        if len(ak) >= 4 and (ak in rnk or fk in rnk):
            return r
    return None


def main():
    if not PACK_REPO.exists():
        print(f"ERROR: PACK_REPO not found: {PACK_REPO}", file=sys.stderr)
        sys.exit(1)

    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    SCREENS_DIR.mkdir(parents=True, exist_ok=True)

    readme_rows = parse_readme(PACK_REPO / "ReadMe.md")
    subcats = load_subcategories(PACK_REPO)

    raw_apps = []
    seen_appids = set()

    buckets = [
        ("base_pack", "base"),
        ("apps_source_code", "extra"),
        ("non_catalog_apps", "extra"),
    ]

    for top_dir, pack_name in buckets:
        base_path = PACK_REPO / top_dir
        if not base_path.exists():
            continue
        for fam_path in sorted(base_path.rglob("application.fam")):
            fam_apps = parse_fam(fam_path)
            app_dir = fam_path.parent
            rel_dir = str(app_dir.relative_to(PACK_REPO))
            folder = app_dir.name
            for fa in fam_apps:
                apptype = str(fa.get("apptype", ""))
                if apptype and apptype not in ("EXTERNAL", ""):
                    continue
                appid = str(fa.get("appid", "")).strip()
                if not appid:
                    continue
                if appid in seen_appids:
                    print(f"WARN: duplicate appid {appid} in {rel_dir}, skipping", file=sys.stderr)
                    continue
                seen_appids.add(appid)

                name = str(fa.get("name", appid)).strip()
                if "[DO NOT BUILD]" in name.upper():
                    continue
                category = norm_cat(str(fa.get("fap_category", "")))
                cat_slug = CAT_SLUGS.get(category, "tools")
                subcat = subcats.get(appid, "")

                icon_rel = fa.get("fap_icon")
                icon_assets_rel = fa.get("fap_icon_assets")
                icon_copied = False
                if isinstance(icon_rel, str):
                    icon_src = app_dir / icon_rel
                    if icon_src.exists() and icon_src.is_file():
                        shutil.copy2(icon_src, ICONS_DIR / f"{appid}.png")
                        icon_copied = True

                screen_info = find_best_screenshot(
                    app_dir,
                    icon_rel if isinstance(icon_rel, str) else None,
                    icon_assets_rel if isinstance(icon_assets_rel, str) else None,
                )
                has_screen = False
                screen_dims = None
                if screen_info:
                    sp, sw, sh = screen_info
                    dst = SCREENS_DIR / f"{appid}.png"
                    shutil.copy2(sp, dst)
                    has_screen = True
                    screen_dims = [sw, sh]

                entry = {
                    "appid": appid,
                    "name": name,
                    "pack": pack_name,
                    "sourceDir": rel_dir,
                    "folder": folder,
                    "category": category,
                    "categorySlug": cat_slug,
                    "subcategory": subcat,
                    "version": str(fa.get("fap_version", "") or "").strip(),
                    "fap_author": str(fa.get("fap_author", "") or "").strip(),
                    "fap_weburl": str(fa.get("fap_weburl", "") or "").strip(),
                    "fap_description": str(fa.get("fap_description", "") or "").strip(),
                    "readme_snippet": extract_readme_snippet(app_dir),
                    "hasIcon": icon_copied,
                    "hasScreen": has_screen,
                    "screenDims": screen_dims,
                    "wikiPage": WIKI_PAGE_LINKS.get(appid, ""),
                }

                r = match_readme_row(entry, readme_rows)
                if r:
                    entry["readme_name"] = r["name"]
                    entry["readme_author"] = r["author_label"]
                    entry["readme_repo"] = r["repo_url"]
                    entry["readme_remark"] = r["remark"]
                    entry["catalogUrl"] = r["catalog_url"]
                    entry["catalogBadge"] = r["catalog_badge"]
                else:
                    entry["readme_name"] = ""
                    entry["readme_author"] = ""
                    entry["readme_repo"] = ""
                    entry["readme_remark"] = ""
                    entry["catalogUrl"] = ""
                    entry["catalogBadge"] = "none"

                # Resolve best author and repo URL
                entry["author"] = entry["fap_author"] or entry["readme_author"] or ""
                entry["repoUrl"] = entry["fap_weburl"] or entry["readme_repo"] or ""
                # Clean obvious non-author strings
                if entry["author"].startswith("@"):
                    entry["author"] = entry["author"]

                raw_apps.append(entry)

    # Sort: base first, then category, then name
    raw_apps.sort(key=lambda a: (0 if a["pack"] == "base" else 1, a["category"], a["name"].lower()))

    out_file = OUT_DIR / "raw-apps.json"
    out_file.write_text(json.dumps(raw_apps, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Stats
    total = len(raw_apps)
    base_n = sum(1 for a in raw_apps if a["pack"] == "base")
    extra_n = total - base_n
    screens_n = sum(1 for a in raw_apps if a["hasScreen"])
    icons_n = sum(1 for a in raw_apps if a["hasIcon"])
    matched_n = sum(1 for a in raw_apps if a["readme_name"])
    with_desc = sum(1 for a in raw_apps if a["fap_description"] or a["readme_snippet"] or a["readme_remark"])
    cats = {}
    for a in raw_apps:
        cats[a["category"]] = cats.get(a["category"], 0) + 1

    print(f"Extracted {total} apps (base={base_n}, extra={extra_n})")
    print(f"Icons: {icons_n}/{total}, Local screenshots: {screens_n}/{total}")
    print(f"ReadMe matched: {matched_n}/{total}, With some text: {with_desc}/{total}")
    print("Categories:", json.dumps(cats, sort_keys=True))


if __name__ == "__main__":
    main()
