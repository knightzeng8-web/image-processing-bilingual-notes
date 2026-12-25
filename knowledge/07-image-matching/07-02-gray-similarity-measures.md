# 07-02 · 灰度相关匹配测度：MAD、SAD、SSD、NCC / Gray-Level Matching Measures: MAD, SAD, SSD, and NCC

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `similarity` · `formula` · `calculation`

> **Formula / 公式：** `MAD=(1/MN)Σ|S−T|; SAD=Σ|S−T|; SSD=Σ(S−T)²; NCC=max of normalized correlation`

## 中文

- MAD（平均绝对差）= (1/MN)Σ|S(x,y)−T(x,y)|；SAD（绝对差和）=Σ|S−T|。两者都取最小值。固定模板尺寸时 MAD 只是 SAD 除以常数 MN，候选窗口的排序完全相同。
- SSD（误差平方和）=Σ(S−T)²，也取最小值；它对大的单点误差平方后惩罚更重，因此结果可能不同于 SAD。SAD、MAD 对整体亮度差敏感；NCC 归一化可抵消部分增益/亮度变化。
- NCC（归一化互相关）：将窗口与模板的互相关除以各自能量/模长，得到归一化值（常见为去均值相关系数），越相似越接近 1，取最大值。归一化使它对整体比例增益不敏感；去均值版本还可抑制恒定亮度偏移，但分母为 0 的窗口要单独处理。
- 总结方向：MAD、SAD、SSD 取最小；NCC 取最大。SAD/MAD 是 L1 型、稳健但绝对值不光滑；SSD 是 L2 型，对离群大幅误差更重。它们都不具旋转、缩放不变性，仅在固定尺度和方向下比较有效。

## English

- MAD (mean absolute difference) = (1/MN)Σ|S−T|; SAD (sum of absolute differences) = Σ|S−T|. Both are minimized. With a fixed template size, MAD is SAD divided by constant MN, so candidate rankings are identical.
- SSD (sum of squared differences) = Σ(S−T)², also minimized. Squaring penalizes large single-pixel errors strongly, so its ranking may differ from SAD. SAD/MAD are sensitive to global intensity shifts; NCC normalization reduces that sensitivity.
- NCC (normalized cross-correlation): divide the window–template cross-correlation by their energies/norms to get a normalized score (often mean-subtracted correlation coefficient). More similar windows approach 1, so maximize it. Normalization makes it insensitive to a global gain; mean subtraction also handles constant brightness offset; guard zero denominator.
- Summary: MAD, SAD, SSD are minimized; NCC is maximized. SAD/MAD are L1-like and robust but non-smooth; SSD is L2-like and punishes large errors more. None is invariant to rotation/scale; they work for fixed orientation and scale.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
