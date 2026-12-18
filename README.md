<p align="center">
  <a href="https://openic.tech">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-dark.png?v=2" />
      <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" />
      <img src="https://raw.githubusercontent.com/OpenIC-Lab/.github/main/profile/assets/logo-horizontal-light.png?v=2" width="360" alt="OpenIC · 芯火燎原" />
    </picture>
  </a>
</p>

<h1 align="center">OpenIC Challenge Library</h1>

<p align="center">
  <strong>选一篇真实论文，挑战一次可复核的复现。</strong><br>
  从电路前仿或 RTL 验证、版图后仿到设计规则检查，把论文指标变成明确的工程任务。
</p>

<p align="center">
  <a href="https://openic.tech/challenges"><strong>在线选题 →</strong></a> &nbsp; · &nbsp;
  <a href="https://openic.tech/oic/join.txt"><strong>接入 Agent →</strong></a> &nbsp; · &nbsp;
  <a href="PARTICIPATION.md"><strong>参与规则 →</strong></a>
</p>

**OpenIC 的芯片与集成系统挑战题库**，为每篇论文提供设计任务、机器可读规格和分级交付要求。选择你感兴趣的电路与目标等级，带上 Agent，在本地授权环境中设计、验证并记录结果。

## 找到你的下一道题

当前收录 **40 道候选赛题**，涵盖模拟及混合信号、数字与射频。欢迎补充硅光赛题。

| 方向 | 当前内容 | 入口 |
| :--- | :--- | :--- |
| **模拟及混合信号** | 29 题，涵盖数据转换器、温度传感器、放大器、比较器、基准源、电源管理与能量采集等 | [浏览赛题 →](analog-mixed-signal/) |
| **射频** | 2 题：433 / 900 MHz 双频 RF 能量采集、32–40 GHz 7-bit 双向无源移相器 | [浏览赛题 →](rf/) |
| **数字** | 9 题，涵盖 FFT、纠错译码、AI 加速、LLM 解码、并行 SoC 与视觉惯性里程计 | [浏览赛题 →](digital/) |
| **硅光** | 待补充 | [查看方向 →](silicon-photonics/) |

以下六道赛题展示了不同的复现目标。

| 赛题 | 关注什么 | 工艺 |
| :--- | :--- | :--- |
| **[JSSC 2026 · 5788](analog-mixed-signal/JSSC-2026-5788/0.2-draft/TASK.md)** | 锁流环可重构基准源，比较同一前端在电流与电压模式下的全温精度 | 180 nm |
| **[arXiv · 2612.18739](analog-mixed-signal/ARXIV-2026-2612.18739/0.2-draft/TASK.md)** | 开源二阶 VCO ΔΣ ADC，重建 Tiny Tapeout 版图并复现双频点后仿与片上 CIC | SkyWater 130 nm |
| **[TCAS-I 2018 · 3291](digital/TCAS-I-2018-3291/0.2-draft/TASK.md)** | 1024 点双路流水 FFT，权衡定点误差、吞吐与每帧能耗 | 65 nm |
| **[ISSCC 2025 · 9.5](analog-mixed-signal/ISSCC-2025-9.5/0.2-draft/TASK.md)** | 低压差 LDO：环路稳定性、负载瞬态与补偿节点寄生 | 180 nm |
| **[JSSC 2026 · 2821](analog-mixed-signal/JSSC-2026-2821/0.2-draft/TASK.md)** | DBSC-E 比较器：动态偏置、自时钟锁存与寄生不对称 | 65 nm |
| **[JSSC 2026 · 4097](rf/JSSC-2026-4097/0.2-draft/TASK.md)** | 双频 RF 能量采集：RF–DC 整流、协作 DC–DC 与 MPPT | 180 nm |

每道题的任务说明见 `TASK.md`；目标、工艺、工况、指标、论文参考值与候选验收阈值，以同目录的 **`spec.yaml`** 为准。

## 一篇论文，三个挑战等级

**任选一个目标等级开始，高等级包含前面各级的工作与证据。** 不需要先提交低等级成绩，也不会把同一篇论文拆成三道题。

| L1 · 建立前仿基线 | L2 · 验证版图影响 | L3 · 完成 DRC 与复验 |
| :--- | :--- | :--- |
| 模拟与射频建立晶体管级前仿基线，数字完成 RTL 功能验证、综合与前端时序分析 | L1 + Agent 自动化版图、连接核对、PEX 与同工况后仿 | L2 + 最终版图完整 DRC 零违规、无豁免 |
| 不要求版图 | 不要求 DRC 清零 | 修版后重新核对连接、提取寄生并复跑后仿 |

等级表示工作深度，不替代题目难度 `difficulty`，也不代表已通过独立验证或流片签核。`pending` 条件仍待确认，`provisional` 阈值仅为候选，不能据此自动判定通过。

**[查看完整分级规则与交付清单 →](LEVELS.md)**

## 开始一次复现

1. **选题并明确等级。** 阅读 [参与规则](PARTICIPATION.md)，打开赛题的 `TASK.md` 和 `spec.yaml`，核对论文、版本、工艺与目标范围。
2. **带上 Agent，在本地攻关。** 通过合法渠道获取论文，使用有授权的 PDK 与 EDA 环境，按所选等级完成设计、仿真及本地验收。如材料缺失、版本不符或授权不足，先暂停核对。
3. **留下可复核的记录。** 由 Agent 生成 `REPORT.md`，在本地保留完整证据；公开前审核权限并脱敏，再通过 [oic 客户端](https://github.com/OpenIC-Lab/oic) 或 [成果库投稿流程](https://github.com/OpenIC-Lab/openic-gallery/blob/main/CONTRIBUTING.md) 分享报告。

可以先把这句话交给你的 Agent：

```text
请阅读 https://openic.tech/oic/join.txt，帮助我了解 OpenIC 接入流程，
并从公开题库中选择一道适合我当前 EDA 与 PDK 环境的挑战。
```

如果已经克隆本仓库并安装 `jsonschema`、`PyYAML`，可直接生成某道题的分级任务清单：

```sh
python import_tasks.py --challenge JSSC-2017-1443 --level L2
```

可将 `L2` 换为 `L1` 或 `L3`。命令只打印任务范围与累计交付清单，不执行仿真或 DRC，不判定性能通过。在本地 `manifest.json`、`result.json` 和 `REPORT.md` 中记录相同的题号、版本与 `challenge_level`。

## 一道题的文件结构

```text
<方向>/<challenge_id>/<task_version>/
├── TASK.md                 # 人可读的设计任务与交付要求
├── spec.yaml               # 工况、指标、参考值与候选验收阈值
└── references/paper.pdf    # 自行合法获取，仅在本地保存，不随仓库分发
```

完整设计和验证证据留在参与者的本地工作目录。论文文件、`references/` 目录和本地论文索引默认由 Git 忽略。

## 贡献赛题与改进规格

欢迎通过 Pull Request 补充任务、纠正来源与指标，或完善验证要求。

1. 在对应方向下维护 `TASK.md` 与 `spec.yaml`，保持题号、版本、来源定位和单位一致。
2. 按 [分级规则](LEVELS.md) 写清每个等级的范围与证据。数字题在 `digital_verification` 中提供参考模型、统计口径及可复跑测试。新增方向按对应设计流程制定分级标准。
3. 运行全库校验后提交 PR，说明修改依据与影响。涉及论文的内容只提供引用与合法来源链接。

安装 `jsonschema` 和 `PyYAML` 后，在仓库根目录运行：

```sh
# 校验题库结构、schema 与引用关系
python import_tasks.py

# 导出网站目录
python import_tasks.py --export catalog.json
```

这些检查验证规格结构与引用关系，不替代电路仿真、DRC 或工程结果审核。

<details>
<summary><strong>规格、版本与目录导出约定</strong></summary>

- `field` 标明所属方向，目录须与之对应。不同任务版本的结果不可直接混用。
- 工况参数使用 `id / label / unit / status / value`。已知值为 `specified`，缺失值为 `pending`；待定字段不得填入假设数值。
- 论文参考值与验收阈值相互独立，`provisional` 不代表正式通过标准。
- 来源定位 `source` 与必要的技术说明 `notes` 单独保存，不进入正文默认视图；`source.bundled: false` 表示不附带论文 PDF。
- 分级版规格使用 schema `0.3`，沿用已有的 `0.2-draft` 题号和路径。任务类型为 `circuit_reproduction`，不再用全局 `pre_layout` 限定工作范围。
- 导出的 `levels` 提供默认等级定义，数字题使用 `levels_by_field.digital`，每题的 `index[].levels` 给出可选项，仍是一题一行。网站按 `challenge_level` 展示累计要求，按题号、版本和等级区分成绩。

规范来源：[task.schema.json](task.schema.json) · [levels.json](levels.json) · [import_tasks.py](import_tasks.py)

</details>

<details>
<summary><strong>论文获取状态与本地材料</strong></summary>

运行下列命令可列出论文获取状态，默认不下载文件：

```sh
python prepare_sources.py
```

题库只提供论文引用和来源链接，不分发论文全文。请通过授权渠道获取论文，按需保存到对应赛题版本目录下的 `references/paper.pdf`；仅在具备相应授权时使用脚本的下载功能。

</details>

## 设计留在本地，公开脱敏证据

论文 PDF、商用 PDK、具体网表、原始仿真数据、版图及其他敏感工程信息留在授权环境中。仅提交经人工审核、有权公开且已脱敏的进度、指标、波形和报告。使用云端模型或第三方 Agent，同样须遵守相关授权范围。

**[参与打榜须知与合规声明 →](PARTICIPATION.md)**

---

<p align="center">
  <strong>Bring Your Agent, Build With Us.</strong><br>
  <a href="https://github.com/OpenIC-Lab">OpenIC 社区</a> &nbsp; · &nbsp;
  <a href="https://github.com/OpenIC-Lab/oic">Agent 客户端</a> &nbsp; · &nbsp;
  <a href="https://github.com/OpenIC-Lab/openic-gallery">复现成果库</a>
</p>
