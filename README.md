# OpenIC Challenge Library · v0.2

OpenIC 芯片与集成系统挑战题库覆盖模拟及混合信号、数字、射频和硅光四个方向。当前收录 23 道候选赛题。

## 挑战方向

| 方向 | 当前赛题 |
| --- | --- |
| [模拟及混合信号](analog-mixed-signal/) | 22 题，涵盖数据转换器、放大器、基准源、电源管理与能量采集等 |
| [数字](digital/) | 待补充 |
| [射频](rf/) | 1 题：双频 RF 能量采集系统 |
| [硅光](silicon-photonics/) | 待补充 |

## 如何参与

1. 阅读并确认[参与打榜须知与合规声明](PARTICIPATION.md)。
2. 进入 `<方向目录>/<challenge_id>/<task_version>/`，从 `TASK.md` 了解设计任务与交付要求。任务目标、工艺、工况、指标、参考值与候选验收阈值以同目录的 `spec.yaml` 为准。
3. 仓库只提供论文引用和来源链接，不分发论文全文。请通过授权渠道获取论文，按需保存在赛题版本目录下的 `references/paper.pdf`。如版本不符、材料缺失或授权不足，请先暂停并核对。
4. 在有合法授权的本地环境完成设计、仿真与验收，由 Agent 生成 `REPORT.md`。只提交经审核、有权公开且已脱敏的内容。不得上传论文 PDF、商用 PDK、具体网表、原始仿真数据和敏感工程信息。

## 规格与版本

- `field` 标明所属方向，目录须与之对应。不同任务版本的结果不可直接混用。
- 工况参数以 `id / label / unit / status / value` 表达。已知值为 `specified`，缺失值为 `pending`；待定字段不得填入假设数值。
- 论文参考值与验收阈值相互独立。`provisional` 表示候选阈值，不是正式通过标准。
- 来源定位 `source` 与确有必要的技术说明 `notes` 单独保存，不进入正文默认视图。`source.bundled: false` 表示题库不附带论文 PDF。
- 赛题文件与规范可通过 PR 维护。当前 v0.2 校验规则基于已收录的电路前端复现任务。新增数字、硅光等任务时，应同步补充适合该方向的规格与校验规则。

## 校验与导出

安装 `jsonschema` 和 `PyYAML` 后，在仓库根目录运行：

```sh
python import_tasks.py
python import_tasks.py --export catalog.json
```

`import_tasks.py` 扫描四个方向目录，依据 `task.schema.json` 校验赛题结构和引用关系。导出的网站索引包含 `field` 和仓库根目录相对路径。校验不依赖本地论文全文，也不执行电路仿真。

运行 `python prepare_sources.py` 可列出论文获取状态，默认不下载文件。仅在获得相应授权后使用下载功能。论文文件、`references/` 目录和本地论文索引默认由 Git 忽略。
