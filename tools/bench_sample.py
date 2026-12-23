#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bench_sample.py — TRIVIAL-GEN-BENCH-01 首批采样与标注（只读源文件）。

分层：按 TODO(claim) 密度档（30/26/22/20/其他）每档抽 N 个文件，
自动标注 proof_mode（模板形态判定），输出 CSV + 采样框声明。
不修改任何 .lean。
"""
import argparse
import csv
import json
import os
import random
import re
from collections import defaultdict
from pathlib import Path

TODO = re.compile(r"^-- TODO\(claim\): (\S+)", re.M)
HOLLOW_LEFT = re.compile(
    r"^\s*(?:theorem|lemma|def|abbrev)\s+[\w'.]+[^\n:]*:\s*True\s*:=\s*(?:trivial|by\s+trivial)\b",
    re.M,
)
RFL = re.compile(r":=\s*(?:by\s+)?rfl\b")
SIMP = re.compile(r":=\s*by\s+simp\b")
BOOL = re.compile(r":\s*True\s*[∧/\\]")
DOC = re.compile(r"^-- TODO\(doc\):", re.M)


def classify(text: str) -> str:
    """按标注规范 §3 判 proof_mode。"""
    if HOLLOW_LEFT.search(text):
        return "T-TRIVIAL"
    if TODO.search(text):
        return "T-TRIVIAL"
    if SIMP.search(text):
        return "T-SIMP"
    if RFL.search(text):
        return "T-RFL"
    if BOOL.search(text):
        return "T-BOOL"
    return "T-REAL"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--per-tier", type=int, default=30)
    ap.add_argument("--seed", type=int, default=20261223)
    ap.add_argument("--out", default="bench_batch01.csv")
    ap.add_argument("--frame", default="bench_batch01_frame.md")
    args = ap.parse_args()

    root = Path(args.root) / "sylva_formalization"
    files = []  # (relpath, density, path)
    for dp, dns, fns in os.walk(root):
        for fn in fns:
            if not fn.endswith(".lean"):
                continue
            p = Path(dp) / fn
            t = p.read_text(encoding="utf-8", errors="replace")
            n = len(TODO.findall(t))
            if n == 0:
                continue
            rel = str(p.relative_to(Path(args.root))).replace("\\", "/")
            files.append((rel, n, p))

    tiers = defaultdict(list)
    for rel, n, p in files:
        tier = n if n in (30, 26, 22, 20) else "other"
        tiers[tier].append((rel, n, p))

    rng = random.Random(args.seed)
    rows = []
    tier_stats = {}
    for tier in (30, 26, 22, 20, "other"):
        pool = tiers.get(tier, [])
        k = min(args.per_tier, len(pool))
        chosen = rng.sample(pool, k) if pool else []
        tier_stats[tier] = {"pool": len(pool), "sampled": k}
        for rel, n, p in chosen:
            t = p.read_text(encoding="utf-8", errors="replace")
            names = TODO.findall(t)
            mode = classify(t)
            topic_m = re.search(r"SYLVA_([A-Za-z0-9]+)", Path(rel).name)
            topic = topic_m.group(1) if topic_m else Path(rel).stem
            for i, name in enumerate(names[:5]):  # 每文件最多 5 条，控制体量
                rows.append({
                    "id": f"B01-{len(rows)+1:05d}",
                    "file": rel,
                    "line": -1,
                    "slot_name": name,
                    "topic": topic,
                    "decl_kind": "theorem",
                    "proof_mode": mode,
                    "template_density": n,
                    "section_idx": i,
                    "name_suffix": name,
                })

    out = Path(args.out)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["id"])
        w.writeheader()
        w.writerows(rows)

    frame = Path(args.frame)
    frame.write_text(
        f"""# TRIVIAL-GEN-BENCH-01 首批采样框声明（C-012 强制）

- **日期**: 2026-12-23
- **抽样单元**: Lean 文件（分层：TODO 密度档 30/26/22/20/other）
- **抽样框**: 模板生成族（S10-OBS-01 指纹；TODO(claim) 密度>0 的文件）
- **排除**: 真实证明密集文件（T-REAL 对照集另立，本批不含）
- **seed**: {args.seed} · **per-tier**: {args.per_tier}
- **分层池/抽样**: {json.dumps(tier_stats, ensure_ascii=False)}
- **产出**: {out.name}（{len(rows)} 行，每文件最多 5 条槽位）
- **偏差声明**: 本批结论只度量生成器指纹的可识别/可压缩/可蒸馏性，**不得外推**到真实数学证明能力。
- **标注规则**: 模板形态自动标注（T-TRIVIAL 主导）；边界形态待人工复核（kappa 门禁在双人批生效）。
""",
        encoding="utf-8",
    )
    print("rows:", len(rows))
    print("tiers:", tier_stats)
    print("out:", out, "| frame:", frame)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
