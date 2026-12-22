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
