#!/usr/bin/env python3
"""Generate conjecture index from conjectures/registry.yaml.

Dependency-free on purpose: parses the small, fixed YAML subset used by this
repo. Generated tables must never be hand-edited; run this script instead.

Usage:
    python3 tools/gen_index.py            # write CONJECTURES.generated.md
    python3 tools/gen_index.py --check    # fail if generated file is stale
"""
import argparse
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "conjectures", "registry.yaml")
OUT = os.path.join(ROOT, "CONJECTURES.generated.md")

FIELDS = ("id", "title", "source_repo", "source_path", "mechanism",
          "relation_type", "statement", "falsifier", "if_true_product",
          "status", "project", "registered_at")


def parse(text):
    items = []
    cur = None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("- id:"):
            if cur:
                items.append(cur)
            cur = {"id": stripped.split(":", 1)[1].strip()}
            continue
        if cur is None or ":" not in stripped:
            continue
        if stripped.startswith("#") or stripped.startswith("version:") \
                or stripped.startswith("updated_at:") or stripped.startswith("note:"):
            continue
        key, value = stripped.split(":", 1)
        key = key.strip()
        if key in FIELDS:
            cur[key] = value.strip().strip('"').strip("'")
    if cur:
        items.append(cur)
    return items


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def render(items, digest):
    lines = [
        "# 猜想登记索引（自动生成）",
        "",
        "> 本文件由 `tools/gen_index.py` 生成，**不要手改**。",
        "> 源文件：`conjectures/registry.yaml` · SHA-256 `%s`" % digest,
        "",
        "| ID | 标题 | 关系类型 | 状态 | 项目 | 证伪条件 |",
        "|---|---|---|---|---|---|",
    ]
    for it in items:
        cells = [it.get(k, "-").replace("|", "\\|") for k in
                 ("id", "title", "relation_type", "status", "project", "falsifier")]
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "共 %d 条猜想。" % len(items), ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    with open(REG, "r", encoding="utf-8") as f:
        text = f.read()
    items = parse(text)
    if not items:
        print("ERROR: no conjectures parsed", file=sys.stderr)
        return 2
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    generated = render(items, digest)

    if args.check:
        if not os.path.exists(OUT):
            print("FAIL: generated index missing")
            return 1
        with open(OUT, "r", encoding="utf-8") as f:
            if f.read() != generated:
                print("FAIL: generated index is stale; run gen_index.py")
                return 1
        print("OK: generated index is current (%d conjectures)" % len(items))
        return 0

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(generated)
    print("WROTE %s (%d conjectures, sha=%s)" %
          (os.path.relpath(OUT, ROOT), len(items), digest[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
