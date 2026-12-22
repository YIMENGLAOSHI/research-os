# 灵感池（S0）

每条灵感一行，追加，不覆盖。写成一句可检验的「如果 X 成立，则能做出 Y」。

## 条目格式

```yaml
- id: I-001
  date: 2026-12-22
  source_type: TOE_LIMITATION | REPO_ISSUE | PUBLIC_SOURCE | EXPERIMENT_BUILDING_BLOCK | INTUITION
  source: TOE-SYLVA/DEVELOPMENT_DIRECTIONS.md#1.4
  claim: 如果占位公理可清偿，则能做公理债务仪表盘
  evidence_grade: E0 | E1 | E2 | E3 | E4
  note: 这是直觉，不是证据  # 若为 INTUITION 必填
  verdict: IDEA_ONLY | PROMOTE_TO_S1
```

## 五类来源

| 来源 | 例子 | 默认证据等级 |
|---|---|---|
| `TOE_LIMITATION` | 478 axiom、137 占位、papers/Lean 两张皮 | E2（仓库自述，可核验） |
| `REPO_ISSUE` | `garden-registry` 漏收 6 个仓库 | E2（issue 原文） |
| `PUBLIC_SOURCE` | 新国标、新论文、新政策 | E1 起，需核验后升级 |
| `EXPERIMENT_BUILDING_BLOCK` | 某平台已实现 3217 原子阵列 | E2（论文）/ E1（厂商） |
| `INTUITION` | 人的方向感 | E0，**不得作为立项依据** |

## 硬规则

1. E1 不能直接写成 E2；只能说「X 声称 Y」。
2. 「未找到」写成「截至 YYYY-MM-DD 在 X 库以 Y 检索式未检索到」。
3. 写不出「如果 X 则 Y」的条目标 `IDEA_ONLY`，不进 S1。
4. 每条被提升的灵感必须指向一个 S1 输出（机制链文件）。

## 已登记条目（追加，不覆盖）

```yaml
- id: I-002
  date: 2026-12-22
  source_type: EXPERIMENT_BUILDING_BLOCK
  source: flow-topological-storage/experiments/C1_谱唯一码本/RESULTS.md
  claim: 如果原子连接图可物理实现，则谱指纹可作为可随载体运输的标识
  evidence_grade: E4（经典数值，非物理平台）
  verdict: PROMOTE_TO_S1
  note: 已落地为 flow-topological-storage 项目；唯一性通过、抗抽取证伪

- id: I-003
  date: 2026-12-22
  source_type: EXPERIMENT_BUILDING_BLOCK
  source: flow-topological-storage/experiments/C3_不变量筛选/RESULTS.md
  claim: 如果加权边使代数连通性更鲁棒，则 2 比特单元可能突破 50% 保持率
  evidence_grade: E4（经典值为 0.3466，高于随机 0.25 但低于阈值）
  verdict: PROMOTE_TO_S1
  note: 已登记为 C-007，未立项；不得把高于随机写成成立

- id: I-004
  date: 2026-12-22
  source_type: REPO_ISSUE
  source: flow-topological-storage/experiments/C1_谱唯一码本/RESULTS.md §5
  claim: 如果容量—鲁棒性相变可复用为通用评估器，则能做开放工具而非介质产品
  evidence_grade: E4
  verdict: PROMOTE_TO_S1
  note: 已沉淀为 L1 工具 tools/fts.py 与 FTS-PROTO-0.1
```

## 2026-12-22 · 极限压测涌现的新灵感（S9）

- **I-005 · 连接扰动比原子丢失更值得编码**：C-8 显示 2 比特信号只在边删除下存活，
  可立「抗连接扰动编码」新项目（当前项目不覆盖）。
- **I-006 · 码本健康度通用化**：C-009 的退化陷阱可能污染账号内其他聚类类项目，
  建议对 conformance-kit / score-universal-ir 做一次同类审计。
- **I-007 · 权重通道的诚实边界**：C-6b 消融表明「额外物理自由度」容易伪装成拓扑优势，
  可立「通道归因消融器」工具项目。
