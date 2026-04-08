# Experiment Ledger

`ledger.csv` 是实验台账。任何有研究意义的运行都必须登记。

## 字段说明

- `run_id`：实验唯一编号，建议 `YYYYMMDD-序号`
- `issue_id`：关联 issue，如 `#12`
- `branch`：执行实验时所在分支
- `commit`：对应 commit hash
- `dataset_version`：数据版本号或外部数据 URI
- `config`：配置文件路径
- `seed`：随机种子
- `env`：环境描述，例如 `cuda12.1-py39-torch2.3`
- `checkpoint_uri`：checkpoint 的不可变存储地址
- `metrics`：关键指标摘要
- `ablation_purpose`：本次运行验证什么
- `status`：`planned` / `running` / `done` / `invalid`

## 填写规则

- 结果进入组会或报告前，台账必须完整。
- 被判定为无效的运行也要登记，并写清原因。
- 不允许用“见聊天记录”“见本机输出目录”代替证据。
