# 05-01 · 阈值分割：双峰法、迭代法与 Otsu / Thresholding: Bimodal, Iterative, and Otsu Methods

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `segmentation` · `threshold` · `otsu` · `formula`

> **Formula / 公式：** `Otsu: choose T maximizing σ_B² = w₀·w₁·(μ₀−μ₁)²`

## 中文

- 阈值分割：按 `f(x,y) > T`（或 `< T`）把像素分前景/背景。全局阈值全图用一个 T；局部/自适应阈值随位置变化，适合光照不均。
- 双峰法：目标与背景灰度形成两个明显直方图峰，取两峰之间谷底作为阈值（近似时可取两峰均值）；两峰重叠或谷不明显时失效。
- 迭代选择阈值法：取最小、最大灰度的中点（或给定初值）为 T0；按 T 分两类求均值 μ1、μ2；令 T_new=(μ1+μ2)/2；重复直到 T 不再变化（或变化小于容差）。简单，但可能收敛到局部或受初值影响。
- Otsu 最大类间方差法：对每个可能 T（0~L−1）把像素分为两类，计算两类占比 w0,w1 与均值 μ0,μ1；选使类间方差 σ_B²=w0·w1·(μ0−μ1)² 最大的 T。等价于最小化加权类内方差。自动、无需参数，但光照不均、类间大小悬殊或灰度重叠时会误分。

## English

- Thresholding assigns pixels to foreground/background by f(x,y) > T (or < T). A global threshold uses one T for the whole image; local/adaptive thresholds vary with position and are more robust to uneven illumination.
- Bimodal method: when foreground and background form two clear histogram peaks, choose the valley between them (a simple approximation is the mean of peak positions). It fails when peaks overlap or no valley exists.
- Iterative threshold selection: start from the midpoint of minimum and maximum gray (or a given initial T0); split pixels into two classes, compute their means μ1 and μ2, update T=(μ1+μ2)/2, and repeat until T stops changing (or change is below tolerance). Simple, but may depend on initialization.
- Otsu chooses T maximizing between-class variance. For each T, split pixels into two classes with proportions w0,w1 and means μ0,μ1; select the T with maximum σ_B²=w0·w1·(μ0−μ1)², which is equivalent to minimizing weighted within-class variance. It is automatic but can fail under uneven illumination, very unequal class sizes, or overlapping gray distributions.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
