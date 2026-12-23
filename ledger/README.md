# append-only 决策台账

本目录只追加，不修改历史行。勘误另立新行，指向原记录的 SHA-256。

## 行格式

```yaml
- ts: 2026-12-22T14:20:00+08:00
  step: S4
  subject: C-001 谱指纹
  action: GO
  reason: 四门通过；零硬件阶段两周内可出 E4
  refs: [conjectures/C-001, https://github.com/YIMENGLAOSHI/flow-topological-storage/blob/main/docs/立项说明书.md]
  hash: <sha256 of the referenced record>
```

## 不变式

- 决策一旦登记不可改写；
- 失败决策同样登记；
- 状态变更必须能追到一条台账记录；
- 季度回顾统计 `REFUTED` / `NOT_VERIFIED` 数量，如实报数。

## 观察项

结构/事实发现登记于 `ledger/observations.yaml`（append-only）。观察项不带判定；长出可证伪陈述后升格为猜想。
