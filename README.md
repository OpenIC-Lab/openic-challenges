# OpenIC Challenge Library

OpenIC 芯片与集成系统挑战题库覆盖模拟及混合信号、数字、射频和硅光四个方向。当前收录 23 道候选赛题。

## 挑战方向

| 方向 | 当前赛题 |
| --- | --- |
| [模拟及混合信号](analog-mixed-signal/) | 22 题，涵盖数据转换器、放大器、基准源、电源管理与能量采集等 |
| [数字](digital/) | 待补充 |
| [射频](rf/) | 1 题：双频 RF 能量采集系统 |
| [硅光](silicon-photonics/) | 待补充 |

## 每道题均可选择三个等级

一篇论文对应一道题，不把三个等级拆成三道题。可直接选择任意等级，无需先提交低级别成绩，但高等级必须包含前面各级的工作和证据。

| 等级 | 挑战目标 | 完成范围 |
| --- | --- | --- |
| L1 · 前仿真 | 复现电路性能基线 | 晶体管级设计、测试平台与前仿性能对照，不要求版图 |
| L2 · 版图与后仿真 | 验证实际版图对性能的影响 | L1 + Agent 自动化版图、连接核对、寄生提取（PEX）和同工况后仿；不要求 DRC 清零 |
| L3 · DRC 通过 | 在保持后仿性能的同时解决全部设计规则违例 | L2 + 最终版图完整 DRC 零违规、无豁免；修版后重新核对连接、提取与后仿 |

详见[分级规则与交付清单](LEVELS.md)。等级表示工作深度，不替代题目难度 `difficulty`，也不代表已通过独立验证。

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
- 赛题文件与规范可通过 PR 维护。分级版规格使用 schema `0.3`，沿用已有的 `0.2-draft` 题号和路径。任务类型现为 `circuit_reproduction`，不再用全局 `pre_layout` 限定工作范围。新增数字、硅光等任务时，须根据对应的设计流程制定分级标准。

## 校验与导出

安装 `jsonschema` 和 `PyYAML` 后，在仓库根目录运行：

```sh
python import_tasks.py
python import_tasks.py --export catalog.json
python import_tasks.py --challenge JSSC-2017-1443 --level L2
```

前两条命令分别校验全库、导出网站目录。目录的 `levels` 提供等级定义，每题的 `index[].levels` 给出可选项，仍是一题一行。网站按选中的 `challenge_level` 展示累计要求，按题号、版本和等级区分成绩。

第三条命令生成一份 L2 任务清单；可换为 `L1` 或 `L3`。在本地 `manifest.json`、`result.json` 和 `REPORT.md` 中记录 `challenge_level`。命令不执行仿真或 DRC，也不会把待审核的性能标为通过。

运行 `python prepare_sources.py` 可列出论文获取状态，默认不下载文件。仅在获得相应授权后使用下载功能。论文文件、`references/` 目录和本地论文索引默认由 Git 忽略。
