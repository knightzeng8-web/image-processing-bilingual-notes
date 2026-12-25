# 07-03 · 快速匹配测度：SSDA 与 SATD / Fast Matching Measures: SSDA and SATD

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `ssda` · `satd` · `speed`

## 中文

- SSDA（序贯相似性检测算法）：对每个候选窗口，把模板与窗口的像素绝对差（常先去均值）逐点累加；在累加过程中若误差已超过预设阈值 T，立即停止并排除该窗口。只有误差始终很小的候选才会被完整算完。
- SSDA 为什么快：大多数错误位置在累加前几个像素时就超过阈值，只计算了少数点；累计到阈值所需点数越多通常表示越相似。阈值 T 的大小影响速度与是否漏掉好候选；去均值后对亮度偏移更稳。
- SATD（Sum of Absolute Transformed Differences）：先求窗口与模板的残差 e=S−T，对 e 做二维 Hadamard 变换 H，再对变换系数取绝对差之和：SATD=Σ|H(e)|（归一口径按题目），取最小值。它相当于在变换域度量残差，能用加减实现，适合硬件/快速编码。
- 区别：SAD 直接在灰度域对残差取绝对值求和；SATD 先 Hadamard 变换再取 L1，能量集中和去相关可能使其更贴合视觉误差；SSDA 与它们不是同一种“距离”，而是一种提前终止的加速策略。

## English

- SSDA (sequential similarity detection algorithm): for each candidate window, accumulate absolute template–window differences pixel by pixel (often after mean removal). If the running error exceeds a preset threshold T, stop immediately and reject the window. Only very similar candidates are fully evaluated.
- Why fast: most wrong positions exceed T after only a few pixels. More accumulated points before reaching the threshold generally indicates a better candidate. Threshold choice trades speed against missing good candidates; mean removal increases robustness to brightness offset.
- SATD (sum of absolute transformed differences): compute residual e=S−T, apply a 2-D Hadamard transform H, then sum absolute transformed coefficients: SATD=Σ|H(e)| (normalization per convention), minimized. It measures error in a transform domain, uses only additions/subtractions, and suits fast hardware/codec search.
- Distinction: SAD sums absolute residuals in the intensity domain; SATD adds a Hadamard transform before the L1 sum, decorrelating and compacting residual energy. SSDA is not a new distance but an early-termination acceleration strategy.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
