# Decision Log

记录关键研究方向、假设、claim 和被废弃方案。任何改变论文叙事或实验解释的决策，都要登记。

| date | decision_id | related_issue | status | summary | rationale | evidence | owner | next_action |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-08 | DEC-000 | repo-bootstrap | active | 建立 GitHub 混合式科研协作骨架 | 多人协作需要统一的代码流转、实验台账和决策记录 | `README.md`, `experiments/ledger.csv`, `.github/` 模板 | PI | 持续维护 branch protection 与 PR 证据要求 |
| 2026-04-09 | DEC-001 | roadmap-bootstrap | active | 采用 `M0 -> M1 -> M2 -> M3` 分阶段研究路线 | 先固定 baseline 与 protocol，再推进诊断、补测和增量更新，可避免学生在不同评测口径下各自推进 | `docs/research-roadmap.md`, `docs/hypotheses.md` | PI | 按里程碑推进 issue #1-#5 并补充后续算法性任务 |

## 状态说明

- `proposed`：待验证或待拍板
- `active`：当前有效
- `retired`：已废弃，不再作为默认路线
