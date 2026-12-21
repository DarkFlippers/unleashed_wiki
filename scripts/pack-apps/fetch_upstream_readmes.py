#!/usr/bin/env python3
"""
Fetch upstream README.md files for pack apps via raw.githubusercontent.com
(no GitHub API rate limit) into scripts/pack-apps/.upstream_readmes.json.
"""
import concurrent.futures
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DIR = Path(__file__).resolve().parent
RAW_APPS = DIR / "raw-apps.json"
OUT_FILE = DIR / ".upstream_readmes.json"

HEADERS = {"User-Agent": "UnleashedWiki-DocFetcher/1.0"}


def github_raw_candidates(url: str) -> list[str]:
    if not url or "github.com/" not in url:
        return []
    u = url.split("#")[0].split("?")[0].rstrip("/")
    # Skip PR/commit/issues URLs
    if re.search(r"/(pull|issues|commit|commits|releases)/", u):
        # Still try repo root!
        m = re.match(r"https?://github\.com/([^/]+)/([^/]+)", u)
        if not m:
            return []
        owner, repo = m.group(1), m.group(2)
        return [
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
        ]

    # /tree/<branch>/<subpath> or /blob/<branch>/<subpath>
    m = re.match(r"https?://github\.com/([^/]+)/([^/]+)/(?:tree|blob)/([^/]+)(?:/(.*))?$", u)
    if m:
        owner, repo, branch, sub = m.group(1), m.group(2), m.group(3), (m.group(4) or "").strip("/")
        cands = []
        if sub:
            if sub.lower().endswith(".md"):
                cands.append(f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{sub}")
            else:
                base = sub.rsplit("/", 1)[0] if re.search(r"\.[a-z0-9]{1,4}$", sub, re.I) else sub
                cands.extend([
                    f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{base}/README.md",
                    f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{base}/readme.md",
                    f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/{base}/.catalog/README.md",
                ])
        cands.extend([
            f"https://raw.githubusercontent.com/{owner}/{repo}/{branch}/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md",
        ])
        return cands

    # Plain https://github.com/<owner>/<repo>
    m = re.match(r"https?://github\.com/([^/]+)/([^/]+)$", u)
    if m:
        owner, repo = m.group(1), m.group(2).removesuffix(".git")
        return [
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/readme.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/ReadMe.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/.catalog/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/main/README.md",
            f"https://raw.githubusercontent.com/{owner}/{repo}/master/README.md",
        ]
    return []


def fetch_url(url: str) -> str | None:
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=7) as resp:
            if resp.status == 200:
                data = resp.read(65536)
                txt = data.decode("utf-8", errors="replace").strip()
                if len(txt) >= 40 and not txt.lstrip().startswith("<!DOCTYPE"):
                    return txt
    except Exception:
        return None
    return None


def fetch_for_repo(key_and_cands):
    key, cands = key_and_cands
    for url in cands:
        txt = fetch_url(url)
        if txt:
            return key, url, txt
    return key, "", ""


def main():
    apps = json.loads(RAW_APPS.read_text(encoding="utf-8"))
    # Deduplicate candidate lists by canonical github url
    url_to_cands = {}
    app_to_key = {}
    for a in apps:
        u1 = a.get("repoUrl") or ""
        u2 = a.get("readme_repo") or ""
        best = u1 if "github.com/" in u1 else (u2 if "github.com/" in u2 else "")
        if not best:
            continue
        cands = github_raw_candidates(best)
        if not cands:
            continue
        key = best.split("#")[0].split("?")[0].rstrip("/")
        url_to_cands[key] = cands
        app_to_key[a["appid"]] = key

    print(f"Fetching upstream READMEs for {len(url_to_cands)} unique GitHub URLs covering {len(app_to_key)} apps...")
    fetched = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for key, raw_url, txt in ex.map(fetch_for_repo, url_to_cands.items()):
            if txt:
                fetched[key] = {"rawUrl": raw_url, "repoUrl": key, "text": txt}

    out = {}
    for a in apps:
        appid = a["appid"]
        key = app_to_key.get(appid)
        if key and key in fetched:
            out[appid] = fetched[key]

    OUT_FILE.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Fetched upstream READMEs for {len(out)}/{len(apps)} apps ({len(fetched)}/{len(url_to_cands)} unique repos) -> {OUT_FILE.name}")


if __name__ == "__main__":
    main()
