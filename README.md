# 质量驱动的 3D 高斯泼溅重建优化研究

本仓库是课题组的协作骨架，不只是代码目录。

目标是让多人并行研究时，所有进入组会、汇报、论文草稿的结果都能回溯到：

- `issue`
- `branch`
- `pull request`
- `commit`
- `experiments/ledger.csv`
- `docs/decision-log.md`

## 协作原则

1. 所有工作都走 `issue -> branch -> pull request -> merge`。
2. 一个 issue 只对应一个清晰目标，不接受“顺手优化一下”。
3. 一个 PR 必须同时说明：
   - 改了什么
   - 这对科研结论意味着什么
4. 任何被引用的结果都必须能定位到实验台账中的一行记录。
5. 数据集、大 checkpoint、训练输出不进 Git；只记录外部不可变 URI 或版本号。

## 目录约定

- `.github/`：GitHub issue / PR 模板与自动检查。
- `docs/decision-log.md`：关键研究决策与 claim 演化记录。
- `experiments/ledger.csv`：实验台账，所有有效运行都必须登记。
- `scripts/check_pr_evidence.py`：PR 说明完整性检查。
- `tasks/`：执行清单与项目经验。

## Issue 类型

- `module-development`：模块开发
- `experiment-reproduction`：实验复现
- `ablation-study`：消融验证
- `evaluation-fix`：评价修正

每个 issue 都要明确：

- 研究问题
- 完成标准
- 交付物
- 需要更新的台账或日志

## Pull Request 要求

PR 必须填写下列内容：

- `Research Hypothesis`
- `Scope`
- `Linked Issue`
- `Experiment Evidence`
- `Expected Metric Movement`
- `Scientific Meaning`
- `Checklist`

未补齐这些部分的 PR 不应合并。

## 实验台账

`experiments/ledger.csv` 是科研证据链的一部分。每一行至少要包含：

- `run_id`
- `issue_id`
- `branch`
- `commit`
- `dataset_version`
- `config`
- `seed`
- `env`
- `checkpoint_uri`
- `metrics`
- `ablation_purpose`
- `status`

## PI Review 节奏

PI 每周至少进行一次集中 review，review 的对象不是“代码写得漂不漂亮”，而是：

- PR 里的证据是否足以支持结论
- 台账是否完整
- 决策日志是否更新
- 结果是否可复现、可复用、可写进论文

## GitHub 侧配置

本地已经准备好模板和检查脚本，但 GitHub 仓库创建、私有仓库设置、分支保护和 required checks 需要在远端完成。操作说明见：

- [docs/github-setup.md](docs/github-setup.md)
