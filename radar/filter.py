#!/usr/bin/env python3
"""Internship Radar - candidate filter.

Reads the internship-list repos that the routine clones alongside this one
(e.g. SimplifyJobs/Summer2026-Internships, vanshb03/Summer2027-Internships),
finds every listings.json under the workspace, and writes
radar/out/new_roles.json: the small set of active, recently-posted roles that
match your target terms.

Stateless by design: it dedupes by a rolling time window (max_age_hours), so
there is no database to maintain and nothing to commit back. A skipped run
just means you might see a role a day late, which the 48h default absorbs.

stdlib only. No network calls. No pip installs. Runs fine in the Default
Claude Code cloud environment.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
import time
from datetime import datetime, timezone

DEFAULTS = {
    # Keep a role if any of these strings appears in its `terms` or title.
    "target_terms": ["Summer 2027", "Spring 2027"],
    # Anything posted within this window counts as "new today".
    "max_age_hours": 48,
    "require_active": True,
    # Where to look for listing files inside the cloned repos.
    "listings_glob": ["**/.github/scripts/listings.json", "**/listings.json"],
    # Never read these paths (this project's own files, git internals, etc.).
    "exclude_path_substrings": ["node_modules", "/out/", "/.git/"],
}


def load_config(path: str) -> dict:
    cfg = dict(DEFAULTS)
    if path and os.path.exists(path):
        try:
            with open(path) as f:
                cfg.update(json.load(f))
        except Exception as e:  # bad/partial config should never kill the run
            print(f"[radar] could not read {path}: {e}; using defaults", file=sys.stderr)
    return cfg


def find_listings(root: str, patterns: list[str], excludes: list[str]) -> list[str]:
    found: set[str] = set()
    for pat in patterns:
        for p in glob.glob(os.path.join(root, pat), recursive=True):
            ap = os.path.abspath(p)
            if any(x in ap for x in excludes):
                continue
            found.add(ap)
    return sorted(found)


def norm_terms(entry: dict) -> list[str]:
    t = entry.get("terms") or []
    if isinstance(t, str):
        t = [t]
    return [str(x) for x in t]


def matches_terms(entry: dict, targets: list[str]) -> bool:
    if not targets:
        return True
    hay = (" ".join(norm_terms(entry)) + " " + str(entry.get("title", ""))).lower()
    return any(t.lower() in hay for t in targets)


def to_epoch(entry: dict) -> float:
    dp = entry.get("date_posted") or entry.get("date_updated") or 0
    try:
        return float(dp)
    except (TypeError, ValueError):
        return 0.0


def main() -> None:
    ap = argparse.ArgumentParser(description="Filter cloned internship lists down to today's matches.")
    ap.add_argument("--root", default=".", help="Workspace root to search (default: current dir).")
    ap.add_argument("--config", default="radar/config.json")
    ap.add_argument("--out", default="radar/out/new_roles.json")
    args = ap.parse_args()

    cfg = load_config(args.config)
    cutoff = time.time() - cfg["max_age_hours"] * 3600

    files = find_listings(args.root, cfg["listings_glob"], cfg["exclude_path_substrings"])
    if not files:
        print("[radar] no listings.json found under root - are the source repos "
              "added to the routine as cloned repositories?", file=sys.stderr)

    rows: list[dict] = []
    seen: set[tuple] = set()
    for fp in files:
        try:
            with open(fp) as f:
                data = json.load(f)
        except Exception as e:
            print(f"[radar] skip {fp}: {e}", file=sys.stderr)
            continue
        listings = data if isinstance(data, list) else data.get("listings", [])
        for e in listings:
            if cfg["require_active"] and not e.get("active", True):
                continue
            dp = to_epoch(e)
            if dp and dp < cutoff:
                continue
            if not matches_terms(e, cfg["target_terms"]):
                continue
            url = e.get("url") or e.get("company_url") or ""
            key = (
                str(e.get("company_name") or e.get("company") or "").lower().strip(),
                str(e.get("title", "")).lower().strip(),
                url,
            )
            if key in seen:
                continue
            seen.add(key)
            rows.append({
                "company": e.get("company_name") or e.get("company") or "",
                "title": e.get("title", ""),
                "locations": e.get("locations") or ([e["location"]] if e.get("location") else []),
                "url": url,
                "terms": norm_terms(e),
                "date_posted": datetime.fromtimestamp(dp, tz=timezone.utc).isoformat() if dp else None,
                # Pass through any hints the scorer can use; missing keys are fine.
                "sponsorship": e.get("sponsorship"),
                "advanced_degree": e.get("advanced_degree") or e.get("degree"),
                "source": e.get("source") or os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(fp)))),
            })

    rows.sort(key=lambda r: r["date_posted"] or "", reverse=True)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w") as f:
        json.dump(
            {
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "window_hours": cfg["max_age_hours"],
                "count": len(rows),
                "roles": rows,
            },
            f,
            indent=2,
        )
    print(f"[radar] {len(rows)} candidate role(s) from {len(files)} listing file(s) -> {args.out}")


if __name__ == "__main__":
    main()
