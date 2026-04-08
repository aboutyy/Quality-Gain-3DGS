# GitHub Setup

当前环境没有安装 `gh`，因此以下 GitHub 侧动作需要在网页端手动完成。

## 1. 创建私有仓库

建议仓库名：`quality-driven-3dgs-research`

- 创建为 `Private`
- 默认分支设为 `main`
- 不勾选自动生成 README、.gitignore 或 license

## 2. 推送本地骨架

```bash
git remote add origin git@github.com:<your-org-or-user>/quality-driven-3dgs-research.git
git push -u origin main
```

## 3. 配置分支保护

在 `Settings -> Branches` 或 rulesets 中，对 `main` 应用以下规则：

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
