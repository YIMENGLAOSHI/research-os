# 猜想登记索引（自动生成）

> 本文件由 `tools/gen_index.py` 生成，**不要手改**。
> 源文件：`conjectures/registry.yaml` · SHA-256 `d906948f60a9742249fad9a3f1f61ccdfd251a95ec22b52e59d0b4350fb534b9`

| ID | 标题 | 关系类型 | 状态 | 项目 | 证伪条件 |
|---|---|---|---|---|---|
| C-001 | 谱指纹可唯一标识连接图 | STRUCTURAL_ANALOGY | REFUTED | flow-topological-storage | 叠加第二指纹后碰撞率 > 1%，或单顶点删除保持率 < 50% |
| C-002 | 占位公理可清偿为定理 | DERIVATION_CANDIDATE | OPEN | null | 可清偿数 < 5 条，或清偿需引入新公理 |
| C-008 | 2 比特在单条边删除下存在弱信号 | EMPIRICAL | SUPPORTED | flow-topological-storage | 扩大样本或换种子后 CI 下界跌破 0.25，或六种不变量不再同向 |
| C-009 | 码本健康度是容量声明的前置条件 | METHODOLOGICAL | SUPPORTED | research-os | 存在一个 effective_K < K 的码本其保持率仍代表真实编码信息 |
| C-003 | 主张—证明双向可追图谱 | DERIVATION_CANDIDATE | OPEN | null | 覆盖率 < 50%，或无法稳定定位主张边界 |
| C-004 | 拓扑层级由谱不变量决定 | STRUCTURAL_ANALOGY | OPEN | null | 等价网络给出不同 k_C，或该函数在连续形变下不守恒 |
| C-005 | 债务保留优于债务清零 | METAMETHODOLOGY | OPEN | null | 无法区分结构性债务与噪声，或保留组产出不高于清零组 |
| C-006 | 鲁棒容量存在 1 比特天花板 | EMPIRICAL | CORRECTED | flow-topological-storage | 任一合格不变量在 K=4、2 顶点丢失后保持率 >= 50% |
| C-007 | 加权连接图能否突破 2 比特 | STRUCTURAL_ANALOGY | PARTIALLY_REFUTED | flow-topological-storage | 在扩展图模型下 K=4 保持率仍 < 50%，或加权边无法在实验平台实现 |

共 9 条猜想。
