# GitHub Setup

当前仓库状态：

- 仓库地址：`https://github.com/aboutyy/Quality-Gain-3DGS`
- 可见性：`PUBLIC`
- 默认分支：`main`
- 已启用的 `main` 保护：
  - 禁止直接向 `main` 合并未审 PR
  - 至少 `1` 个 approval
  - Require conversation resolution
  - Required status check：`pr-evidence-check`

## 1. 当前建议

- 如果后续要纳入未公开数据、校内材料或论文敏感内容，应优先将仓库切回 `Private`。
- 当前公开仓库里不要提交原始数据、补测影像、checkpoint、内部申请材料。
- `Quality Gain 3DGS Proposal.docx` 已被 `.gitignore` 忽略，不会进入版本库。

## 2. 推送工作分支

```bash
git push -u origin <branch-name>
```

## 3. 如需调整分支保护

在 `Settings -> Branches` 或 rulesets 中，`main` 应保持以下规则：

- 禁止直接 push 到 `main`
- Require a pull request before merging
- Require approvals: `1`
- Require conversation resolution before merging
- Require status checks to pass before merging
- 启用的 required check：
  - `PR Evidence Check`

如果有固定 PI 或高年级学生负责 merge，可额外启用：

- Restrict who can push to matching branches

## 4. 建议的仓库设置

- 开启 Issues
- 关闭 wiki（除非明确需要）
- 打开 auto-delete head branches

## 5. Review 约定

每个 PR 至少要有人核查：

- 证据链是否能从 PR 回到 `experiments/ledger.csv`
- 如果 claim 变了，`docs/decision-log.md` 是否更新
- 是否引用了不可复现的本地文件路径
