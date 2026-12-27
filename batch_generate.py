#!/usr/bin/env python3
"""Batch CSV image/texture generator for Meta Muse Image 2.0 (muse-image-2) via ClipRelay AI."""
import argparse
import csv
import os
from pathlib import Path
import requests

API_BASE = "https://cliprelayai.com"
RATES = {
    "1k": 0.005,
    "2k": 0.007,
}


def load_rows(csv_path: Path):
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser(description="Batch render 1K/2K textures and catalog images with Muse Image 2.0.")
    parser.add_argument("--csv", default="assets.csv", help="Input CSV file")
    parser.add_argument("--out", default="outputs", help="Output directory")
    parser.add_argument("--tier", choices=["1k", "2k"], default="2k", help="Default resolution when CSV omits resolution")
    parser.add_argument("--dry-run", action="store_true", help="Estimate batch cost without calling API")
    args = parser.parse_args()

    rows = load_rows(Path(args.csv))
    total = 0.0
    for r in rows:
        tier = (r.get("resolution") or args.tier).strip().lower()
        if tier not in RATES:
            raise ValueError(f"muse-image-2 supports only 1k and 2k (got {tier}).")
        total += RATES[tier]
    print(f"Loaded {len(rows)} assets | Est. cost: ${total:.3f} (1K=$0.005, 2K=$0.007, up to 10 free refs)")
    if args.dry_run:
        return

    api_key = os.environ.get("CLIPRELAY_API_KEY", "").strip()
    if not api_key:
        raise SystemExit("Missing CLIPRELAY_API_KEY environment variable.")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    for idx, row in enumerate(rows, start=1):
        name = row.get("id") or f"asset_{idx:03d}"
        if "/" in name or "\\" in name or ":" in name or name in (".", ".."):
            raise ValueError(f"Invalid row ID on row {idx}")
        tier = (row.get("resolution") or args.tier).strip().lower()
        payload = {
            "model": "muse-image-2",
            "prompt": row["prompt"].strip(),
            "aspect_ratio": (row.get("aspect_ratio") or "1:1").strip(),
            "resolution": tier,
            "n": 1,
        }
        refs = [u.strip() for u in (row.get("image_urls") or "").split("|") if u.strip()]
        if refs:
            payload["image_urls"] = refs[:10]
        resp = requests.post(f"{API_BASE}/v1/images/generations", headers=headers, json=payload, timeout=90)
        resp.raise_for_status()
        img_url = resp.json()["data"][0]["url"]
        img = requests.get(img_url, timeout=90)
        img.raise_for_status()
        dest = out_dir / f"{name}.png"
        dest.write_bytes(img.content)
        print(f"[{name}] Saved ({tier}, ${RATES[tier]:.3f}) -> {dest}")


if __name__ == "__main__":
    main()
