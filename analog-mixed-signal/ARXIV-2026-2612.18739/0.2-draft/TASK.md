# ARXIV-2026-2612.18739

**二阶 VCO ΔΣ ADC 与片上 Sinc³ CIC 的开源复现** · SkyWater 130 nm · Tiny Tapeout SKY26e

在 sky130A 上重新生成作者的 1×2 混合信号版图，从本次生成的 GDS 提取寄生，复现两个输入频点的 **77.2 dB 和 79.5 dB SNDR**，并验证片上抽取、功耗和跨工况稳定性。完整目标为 **L3**。论文给出的是流片前仿真与物理检查结果，所有等级均无需流片或硅片实测。

## 复现起点

- Zhishuai Zhang, [A 1.8-V Second-Order VCO ΔΣ ADC with Linear V-to-I and On-Chip Sinc³ CIC in 130-nm CMOS](https://arxiv.org/html/2612.18739v1)，[arXiv:2612.18739v1](https://arxiv.org/abs/2612.18739v1)，2026-12-11，[DOI](https://doi.org/10.48550/arXiv.2612.18739)。题库只提供引用。可在题库根目录执行 `python prepare_sources.py --id ARXIV-2026-2612.18739` 核验并保存本地 PDF。
- [作者开源工程](https://github.com/Arcadia-1/tt-vco-adc/tree/4786d7e11f042bab5390662965914129fd9d8403)（V3 / `v3_b`，[验证记录](https://github.com/Arcadia-1/tt-vco-adc/blob/4786d7e11f042bab5390662965914129fd9d8403/VERIFICATION.md)）提供电路、RTL、版图生成脚本及参考数据。[终版版图提交](https://github.com/Arcadia-1/tt-vco-adc/tree/b3f02de6c7a6575a045ffb84ed7c7efb1c99e21e)含环振硬件复位 `XMvrst`，可配合[版图浏览器](https://vco-dsm.tokenzhang.com/)对照论文图 4。
- 可按上游许可复用脚本、网表、RTL 和硬化 CIC 宏。记录上游提交、复用范围、本地修改、工具和 PDK 版本。明确区分原样复跑、修改后复跑与独立设计。直接打开已有 GDS、读取结果 JSON 或重画公开波形，只能用于参考核对。

## 挑战等级

按[分级规则](../../../LEVELS.md)任选一级，高等级包含低等级的工作与证据。以 [spec.yaml](spec.yaml) 的工况和指标为准。在题库根目录可生成完整复现清单。

```sh
python import_tasks.py --challenge ARXIV-2026-2612.18739 --level L3
```

- **L1 · 前仿真**　建立双半通道晶体管级基线。每侧保留 OTA-C 积分器、带辅助放大器和电流相减的线性 V-to-I、主动钳位、七级环振、两级相位采样和 4× XOR 电阻 DAC 反馈。用位精确模型核对 CIC 数字输出。将前仿值与论文后仿参考分列，版图专属项标为本级不适用。
- **L2 · 版图与后仿真**　由 Agent 复跑版图生成与布线，输出 GDS、LEF，核对连接并分别提取核心与全芯片。保持前后仿激励、负载、模型边界和计分方式一致，分析 P/N 路由、反馈驱动和 CIC 耦合对失真、功耗与时序的影响。此级可保留已披露的 DRC 违例。
- **L3 · 完整 DRC 与复验**　对合并顶层和 CIC 宏分别跑完整 DRC，零违规、无豁免、不跳过适用规则。用同一 GDS 摘要关联 LVS、PEX、后仿、DRC 和预检，修版后全部复跑。逐项对照作者的物理检查与仿真结果，分别说明差距。

## 版图如何对照

在 **161.0 × 225.76 µm** 边界内，仅用 met1–met4 布线。上部两路模拟电路镜像放置，检查环振保护环、中央 3:3:4 叉指电阻阵列、共质心 OTA、双 MIM 积分电容及匹配反馈走线。以偏置和去耦行隔开下方 467 单元 CIC 宏，宏内使用 met1–met3，14 路相位经 met4 下引。

在作者工程的独立工作副本内，按其 README 配好 ngspice-47、Magic、Netgen 等工具。将 `PDK_ROOT` 指向含 sky130A（open_pdks `0536d02d`）的目录，`TT_TOOLS_DIR` 指向含[模拟版图模板](https://github.com/TinyTapeout/tt-support-tools/blob/main/tech/sky130A/def/analog/tt_analog_1x2.def)的工具仓库。在工程根目录运行以下命令，保留作者的参考文件。

```sh
RUN_PEX=all SYNC_TO_REPO=0 WORK_DIR="$PWD/runs" bash layout/flow.sh openic_v3
```

脚本最后会对比文件摘要。若提示 `DIFF`，保留差异记录，检查生成和提取日志。

1. 比较 `runs/openic_v3/gds/` 下的新 GDS 与作者终版。记录摘要、顶层、边界、层使用和宏位置。若摘要不同，报告逐层几何异或（XOR）差异，区分时间戳、层次变化和实际几何偏差。在本地保留标注版图及差异图。
2. 用 Netgen 核对 53/53 顶层引脚、唯一匹配与零属性错误。用 Magic 从同一份 GDS 做扁平纯电容提取，`cthresh=0.01 fF`。在 `ext/` 下区分 `*_core_pex.spice`（去掉 CIC，参考 1,842 管）与 `*_adc_pex.spice`（完整芯片，参考 9,817 管）。记录器件数与异常电容，不把 C-only 结果当作含线阻的 RC 提取。
3. 对照 Magic `drc(full)` 顶层与宏各 0 错、Tiny Tapeout 预检 16/16。另跑三个时序角的 OpenRCX/OpenSTA，报告宏内与跨边界 setup/hold、提取规则和不确定度。用终版全芯片 PEX 瞬态复查模拟到 CIC 的边界，单列静态与瞬态结果。注意 `scripts/run_pex_hold_check.py` 默认读取仓库里的 GDS 和提取网表，须改指向本次产物。

## 仿真如何计分

**主测试**采用 tt、27 °C、1.80 V，20 MHz 采样，50 kHz 带宽，OSR 200。围绕 0.90 V 共模施加反相正弦，每端峰值 0.15 V，差分峰值 0.30 V（约 −6 dBFS）。按论文 §3 设置每端 500 Ω 源阻及 16 路各 1 pF 负载，Gear 最大步长 0.5 ns。核查实际生成的测试网表，作者 `sim/so_tran.py` 默认电压源直接驱动输入，须显式补入源阻。若另跑直驱对照，单列结果。

| 输入频率（相干采样） | 原始点数 N / 周期数 k | 原始矩形窗 SNDR | CIC 后 SNDR | CIC 后 HD2 / HD3 | 合入噪声后 SNDR |
| --- | --- | --- | --- | --- | --- |
| 14.6484375 kHz | 4096 / 3 | 76.7 dB | **77.2 dB** | −89.6 / −79.3 dBc | 75.0 dB |
| 9.765625 kHz | 2048 / 1 | 69.3 dB | **79.5 dB** | −93.9 / −82.0 dBc | 76.2 dB |

1. **频谱**　用全 BSIM4 模拟与反馈核心（`dig=0`），检查去掉 CIC 后的 14 个采样节点映射。每侧计算相邻相位字的汉明距离，取 `y = yN − yP`。保留连续启动和预热序列，按 `model/fft_metrics.py` 的 `cic3_rtl` 做位精确 64 倍抽取。稳态取连续 64 或 32 个 PCM 点，以 312.5 kS/s、原 k 和矩形窗调用 `score_coherent`，排除直流，谐波计入带内噪声与失真。记录复位、预热长度、抽取相位和截窗起点。作者的 `python scripts/export_v3_report_data.py --offline-check` 可复核公开原始波形，无法从截短记录恢复完整 CIC 历史。
2. **跨角与过载**　按规格的八个工艺、温度、电压组合复跑 14.65 kHz，逐角核对 CIC SNDR 74.3–80.0 dB。作者在模拟核 PEX 上使用 XSPICE 反馈（`dig=1`）。上游脚本按标准单元子电路名替换行为门，扁平网表可能缺少这些层次。核查实际替换数和电平设置。另做两种极端工况下的无复位启动与 12 µs 满轨过载，四次均应保持峰值低于 15 MHz 并回锁约 5 MHz。
3. **噪声和功耗**　独立做环路 AC 与 100 Hz–50 kHz 输入噪声积分。用本次输入噪声（作者典型值 23.9 µV RMS）求噪声受限 SNR，再按规格中的公式将噪声功率和瞬态误差功率相加，求合成 SNDR。区分调制器 301.1 µW、含输出负载的全芯片 PCM 484.2 µW 与旁路 581.4 µW，后两项为作者估算。用 9.77 kHz 的合成 SNDR 和 14.65 kHz 的调制器功耗复核 Schreier FoM 158.4 dB 与 Walden FoM 570 fJ/step。
4. **全芯片功能**　仅在复位有效或时钟保持低电平时改变 `ui_in[0]`。置 0 时检查每 3.2 µs 的 DRDY 上升沿与 15 位有符号 PCM，置 1 时检查 CIC 停钟、14 路原始相位与两个环振监视输出。论文图 6 的约 20 µs、6 帧示例来自复位修改前的 9,395 管版本。本题用本次终版重跑双模式，短记录只验证功能。

## 设计报告（必交）

由 Agent 生成 `REPORT.md`，与 `manifest.json`、`result.json` 记录一致的 `challenge_id`、`task_version` 和 `challenge_level`。本地保存测试平台、测量代码、运行命令、原始证据及分级交付物。

- 说明设计取舍、遇到的问题、修正与验证过程，附带单位和工况的两组频谱、PVT 对照、钳位恢复与 PCM/DRDY 波形。L2/L3 增加版图和物理检查对照。
- **性能指标对比表**按工况列出论文参考值、前仿、后仿、差值和原因。注明模型、版图版本及估算方法，缺测或不可比项说明原因。`pending` 表示待定，`provisional` 为候选阈值，均不自动判定性能通过。

## 数据安全、脱敏与免责声明

遵守[参与打榜须知与合规声明](../../../PARTICIPATION.md)（2026-12-11-v1），核对上游 Apache-2.0、第三方 IP、PDK 与 EDA 的使用权限。完整网表、版图、提取文件、工艺模型、原始波形、完整检查报告、日志及凭据仅留在授权环境，不得上传至平台网站、API 或公开仓库，也不得交给未经授权的第三方服务。仅公开经审核且有权分享的脱敏指标、图表与报告，受限项标为“不公开”。参与者对结果真实性与披露权限负责，本地复现记录不构成独立验证或流片签核。
