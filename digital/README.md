# 数字 · Digital

从一个可验证的数字数据通路开始，逐步复现论文中的吞吐、时序、功耗与面积。每道题包含设计边界、参考模型要求、定向测试和按工况拆分的指标。

| 赛题 | 复现对象 | 工艺 | 规格 |
| --- | --- | --- | --- |
| [ISSCC-2026-31.3](ISSCC-2026-31.3/0.2-draft/TASK.md) | 旋转式双量化 LLM 加速器 | 28 nm CMOS | [spec.yaml](ISSCC-2026-31.3/0.2-draft/spec.yaml) |
| [JSSC-2025-3802](JSSC-2025-3802/0.2-draft/TASK.md) | C-Transformer DNN/SNN 语言模型处理器 | Samsung 28 nm CMOS | [spec.yaml](JSSC-2025-3802/0.2-draft/spec.yaml) |
| [JSSC-2025-3749](JSSC-2025-3749/0.2-draft/TASK.md) | 8 位随机计算存内 CNN 处理器 | 65 nm CMOS | [spec.yaml](JSSC-2025-3749/0.2-draft/spec.yaml) |
| [JSSC-2024-855](JSSC-2024-855/0.2-draft/TASK.md) | FreFlex 稀疏感知动态调频处理器 | 65 nm CMOS | [spec.yaml](JSSC-2024-855/0.2-draft/spec.yaml) |
| [JSSC-2019-1106](JSSC-2019-1106/0.2-draft/TASK.md) | Navion 视觉惯性里程计加速器 | 65 nm CMOS | [spec.yaml](JSSC-2019-1106/0.2-draft/spec.yaml) |
| [JSSC-2019-1970](JSSC-2019-1970/0.2-draft/TASK.md) | Mr.Wolf 八核 RISC-V 边缘计算 SoC | TSMC 40 nm LP CMOS | [spec.yaml](JSSC-2019-1970/0.2-draft/spec.yaml) |
| [TCAS-I-2018-3291](TCAS-I-2018-3291/0.2-draft/TASK.md) | 1024 点双路流水 FFT | 65 nm CMOS | [spec.yaml](TCAS-I-2018-3291/0.2-draft/spec.yaml) |
| [TVLSI-2018-329](TVLSI-2018-329/0.2-draft/TASK.md) | 有限字母表 LDPC 译码器 | 28 nm FD-SOI CMOS | [spec.yaml](TVLSI-2018-329/0.2-draft/spec.yaml) |
| [JETCAS-2017-616](JETCAS-2017-616/0.2-draft/TASK.md) | PolarBear 双架构极化码译码器 | 28 nm FD-SOI CMOS | [spec.yaml](JETCAS-2017-616/0.2-draft/spec.yaml) |

## 从哪一道开始

- 想先练流水线和定点验证，可从 1024 点 FFT 开始。先确认每个频点正确，再提高每秒样本数。
- 想比较架构，LDPC 与 PolarBear 都需要区分单帧延迟和连续帧吞吐。
- 想研究存储和能效，可选 SCIM 或 FreFlex。关注系统能耗边界，充分利用剩余功耗预算。
- 想验证较大的系统，可选 Mr.Wolf 或 Navion。先跑最小数据集排查接口，再按完整配置回放。
- 想做 LLM 解码，可选 ISSCC-2026-31.3 或 C-Transformer。先用缩小的模型逐 token 对齐参考模型，再接外存模型统计每 token 能耗。

## 数字方向的分级交付

从仓库根目录生成清单，例如

```sh
python import_tasks.py --challenge TCAS-I-2018-3291 --level L1
```

| 目标 | 本级新增的本地证据 |
| --- | --- |
| L1 · 前端 | 可综合 RTL、参考模型、自检测试、功能回归、约束、综合网表、等价性检查、静态时序和功耗面积基线 |
| L2 · 物理实现 | Agent 自动化布局布线记录、连接与等价性核对、提取网表、SPEF、布线后 STA、SDF 回标仿真、同工况功耗及前后对照 |
| L3 · 规则检查 | 与 L2 证据同版的全 DUT DRC，零违规、零豁免、零跳过，修版后完整复验 |

高等级包含前级工作。L1 的功能验证可先在通用 RTL 仿真器上进行。若缺少目标工艺的授权标准单元库或存储宏，须标明同工艺 PPA 受阻。异工艺、缩小阵列和软件替代模块的结果需单列。

每次运行固定输入摘要和种子，记录时钟与复位、工艺角、电压、温度、库版本、时序例外和未约束路径。至少给出建立与保持检查、最差裕量、有效吞吐和延迟。说明面积是否含宏及外围，功耗是否含存储、时钟树与空闲期，注明活动文件覆盖率和测量窗口。

论文数值是参考点，候选题的验收门槛尚待审核。评测前先检查功能正确性，按同一数值格式、规模、工况与统计边界比较。图表和日志仅在确认许可且脱敏后分享。

[分级规则](../LEVELS.md) · [参与打榜须知与合规声明](../PARTICIPATION.md) · [返回题库首页](../README.md)
