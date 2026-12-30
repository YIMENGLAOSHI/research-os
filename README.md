# research-os · 科研 + 产品流水线

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/research-os/commits/main) · **research-os 方法与执行线**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 把「挖理论 → 找局限 → 造猜想 → 做实验 → 立项目 → 出产品 → 回流」固化成可复用仓库流程。
> 版本 v1.0 · 2026-12-22 · 第一个落地项目：[`flow-topological-storage`](https://github.com/YIMENGLAOSHI/flow-topological-storage)

## 为什么需要它

账号里已经有成熟的单点纪律：`garden-stage-gate` 管预注册与阶段门，`garden-feasibility/scouting` 管尽调与三门，`scholar-ip-kit` 管前置检索，`evidence-schema` 管证据口径，`conformance-kit` 管标准即代码。但它们彼此不连，而且**没人把理论的局限主动转成新项目的猜想**。

`research-os` 把这些纪律串成一条流水线，并补上缺失的 S2（局限转猜想）和 S9（回流与涌现）。

## 流水线一眼看懂

```
S0 灵感采集  → S1 理论锚定 → S2 局限转猜想 → S3 田忌赛马定位
     → S4 立项四门 → S5 预注册 → S6 零硬件验证 → S7 外协实验
     → S8 产品化 → S9 回流与涌现
```

完整规则见 [`METHOD.md`](METHOD.md)。

## 目录

| 路径 | 作用 |
|---|---|
| `METHOD.md` | 主流程：十步、四门、五态、判据与止损线 |
| `TOE-MAPPING.md` | TOE 概念 → 流程操作；含可直接转猜想的局限清单 |
| `CONJECTURES.md` | 猜想登记册（人类可读） |
| `conjectures/registry.yaml` | 猜想登记册（机器可读，单一事实源） |
| `CONJECTURES.generated.md` | 生成式索引，**不手改** |
| `inspiration/` | S0 灵感池规则 |
| `templates/` | 猜想卡、单页立项书、预注册、阶段门评审、证伪报告、外协实验包模板（由 C-2 回流）、**抽样框声明规范**（C-012 产品化，2026-12-23：样本级判定报告强制附抽样框与偏差区间） |
| `ledger/` | append-only 决策台账 |
| `tools/gen_index.py` | 零依赖索引生成器 |

## 快速开始

```bash
# 1. 校验生成索引是否最新
python3 tools/gen_index.py --check

# 2. 新增灵感 → 用 templates/猜想卡模板.md 填卡 → 追加 registry.yaml

# 3. 重新生成索引
python3 tools/gen_index.py
```

## 三条不可破的纪律

1. **先预注册，再看结果**；失败数据不删，失败报告要发。
2. **结构类比不是数学推导**；TOE 的 `137` 是占位定义，不得当前提。
3. **不申请、不持有专利权益**；专利文档只是无偿公开模板。

## 与生态的关系

- 上游：`TOE-SYLVA`（机制与局限）、`garden-feasibility`（尽调方法）、`evidence-schema`（证据口径）、`scholar-ip-kit`（前置检索）。
- 下游：`flow-topological-storage`（第一个项目）；S9 涌现三仓（2026-12-23）：
  [`axiom-debt-dashboard`](https://github.com/YIMENGLAOSHI/axiom-debt-dashboard)（C-002）、
  [`claim-proof-graph`](https://github.com/YIMENGLAOSHI/claim-proof-graph)（C-003）、
  [`degeneracy-phase-study`](https://github.com/YIMENGLAOSHI/degeneracy-phase-study)（C-010/C-011）。
  [`garden-sand3d-adapter`](https://github.com/YIMENGLAOSHI/garden-sand3d-adapter) — 吞外部生成式工具的样板：零依赖解析 sand3d 的 `.usda` 产出并判可打印性（160 资产 / 1,735 网格），与既有审计器数值互检、判据互补。
- 门户：`yimeng2026`（索引与关系规范）。
- 执行载体（把本仓纪律固化成可复用工具与实例）：
  [`agent-tool-audit`](https://github.com/YIMENGLAOSHI/agent-tool-audit) — S5/S6 判据规范与零依赖审计器：不可自证即视为未生效，无校准集不出「通过」；
  [`scientific-typesetting-kit`](https://github.com/YIMENGLAOSHI/scientific-typesetting-kit) — S8 出版链路：图表公式编号一律由引擎生成，杜绝手写编号漂移；
  [`ctdna-interpretability-audit`](https://github.com/YIMENGLAOSHI/ctdna-interpretability-audit) — 申报文本可复核化落地样例（74 项自检 / 失败 0）；
  [`bigym2-perception-audit`](https://github.com/YIMENGLAOSHI/bigym2-perception-audit) — S6 零硬件验证实例：对 389 份第三方智能体策略做纯静态审计，结论与关键数字全部锁进 CI 断言。**该实例同时是「失败数据不删、失败报告要发」的样例**——原假设先被全量数据推翻，再因换对分层变量而成立，两次转折与一处正文数字笔误均如实写入 `FINDINGS.md`。

## 边界

本仓库不判断科学真伪，只规范「如何把主张、证据、判定记成可复核的记录」。不构成法律意见；「未检索到」不等于「不存在」。
