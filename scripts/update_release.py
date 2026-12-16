#!/usr/bin/env python3
"""Update fnpack.json with a new KuaiyingAuto release.

Usage:
  python scripts/update_release.py --version 1.0.63 --fpk /path/to/KuaiyingAuto-1.0.63.fpk \
      --url https://github.com/kaixin88/kuaiying/releases/download/v1.0.63/KuaiyingAuto-1.0.63.fpk \
      --changelog "update notes" [--os-min-version 1.2.0] [--updated-at 2026-...]
"""
import argparse, datetime, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FNPAK = os.path.join(ROOT, "fnpack.json")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", required=True)
    ap.add_argument("--fpk", required=True)
    ap.add_argument("--url", required=True)
    ap.add_argument("--changelog", required=True)
    ap.add_argument("--os-min-version", default=None)
    ap.add_argument("--updated-at", default=None)
    ap.add_argument("--app", default="KuaiyingAuto")
    args = ap.parse_args()

    with open(FNPAK, "r", encoding="utf-8") as f:
        data = json.load(f)
    app = data["apps"][args.app]

    h = hashlib.sha256()
    with open(args.fpk, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    size = os.path.getsize(args.fpk)
    updated = args.updated_at or datetime.datetime.now().astimezone().isoformat(timespec="seconds")

    rel = {
        "changelog": args.changelog,
        "updated_at": updated,
        "packages": {"all": {"download_url": args.url, "sha256": h.hexdigest(), "size": size}},
    }
    if args.os_min_version:
        rel["os_min_version"] = args.os_min_version
    app.setdefault("releases", {})[args.version] = rel

    with open(FNPAK, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"updated {args.app} {args.version}: size={size} sha256={h.hexdigest()}")

if __name__ == "__main__":
    main()
