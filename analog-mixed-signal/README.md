# 模拟及混合信号 · Analog & Mixed-Signal

OpenIC Challenge Library 的模拟及混合信号方向，目前收录 29 道赛题，涵盖数据转换器、温度传感器、放大器、比较器、基准源、电源管理与能量采集等。

**[开源复现 · 二阶 VCO ΔΣ ADC 与片上 Sinc³ CIC](ARXIV-2026-2612.18739/0.2-draft/TASK.md)**
在 sky130A 上重新生成 Tiny Tapeout 1×2 版图，从同版 GDS 提取寄生，核对双频点 SNDR、八角 PVT 和物理检查结果。

## JSSC 复现选题

| 赛题 | 工艺 | 核心实验 |
| :--- | :--- | :--- |
| [锁流环（CLL）可重构电流与电压基准源](JSSC-2026-5788/0.2-draft/TASK.md) | 180 nm | 在同一批样本上比较单点与两点校准，检验版图寄生对全温精度的影响 |
| [4 μW 可变带宽 ΔΣ 调制器](JSSC-2022-709/0.2-draft/TASK.md) | 180 nm | 固定 OSR 改变采样率，核对带内噪声和功耗随带宽的变化 |
| [280 MS/s 流水线 ADC](JSSC-2018-1878/0.2-draft/TASK.md) | 28 nm | 用同一输入和失配样本对比积分放大器校准前后的谐波 |
| [电阻式温度传感器](JSSC-2018-3356/0.2-draft/TASK.md) | 65 nm | 比较周期拟合和频率拟合，区分跨样本温度误差与短期分辨率 |
| [连续时间 Zoom 音频 ADC](JSSC-2020-1023/0.2-draft/TASK.md) | 160 nm | 在 20 kHz 带宽内验证粗细量化协作、斩波噪声和参考端失真 |
| [余量电流锁定混合 LDO](JSSC-2022-2236/0.2-draft/TASK.md) | 65 nm | 分开评估超低压差下加卸载速度、轻载恢复和电源纹波传递 |

## 参与方式

- 目录结构：`<challenge_id>/<task_version>/TASK.md` 与同目录的 `spec.yaml`。
- 规格中的方向字段：`field: analog_mixed_signal`。
- 从具体赛题的 `TASK.md` 开始，工况、性能指标与候选验收阈值以 `spec.yaml` 为准。
- 论文全文仅在合法授权的本地环境中使用，不属于公开分发内容。

所有赛题遵守 [参与打榜须知与合规声明](../PARTICIPATION.md)。

[返回题库首页](../README.md)
