# 05-05 · Hough 变换检测直线 / Hough Transform for Line Detection

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `segmentation` · `hough` · `line-detection`

> **Formula / 公式：** `ρ = x·cosθ + y·sinθ`

## 中文

- 核心思想：点与线对偶。用参数方程 ρ=x cosθ+y sinθ 表示直线；图像空间的一点在参数空间中对应一条正弦曲线，同一条直线上的多个点在参数空间相交于同一 (ρ,θ)。
- 方法：先提取边缘点；对每个边缘点遍历 θ 求相应 ρ，在参数累加器 A[ρ,θ] 中投票加 1；累加器峰值对应的 (ρ,θ) 就是候选直线。
- 优点：对噪声和断点有很强容错性，边缘不连续仍可通过共线点累积成峰；可扩展到圆、椭圆（参数空间维数增加，计算量大）。
- 注意：ρ/θ 网格太粗定位差、同一直线票分散；太细计算量和内存大。只给一两个点无法确定唯一峰；多条直线共线/平行会产生多个峰，需要阈值和 NMS 等后处理。

## English

- Core idea: point–line duality. A line is ρ=x cosθ+y sinθ. A point in image space maps to a sinusoid in (ρ,θ) parameter space; several collinear image points map to sinusoids intersecting at one common (ρ,θ).
- Algorithm: extract edge points; for each edge point and each θ, compute ρ and add one vote to accumulator A[ρ,θ]. Peaks in the accumulator give candidate line parameters.
- Advantages: strong tolerance to noise and gaps—collinear points still accumulate at a common peak even if the line is broken. It extends to circles/ellipses, at the cost of more parameter dimensions.
- Practical issues: too coarse a ρ/θ grid reduces localization/merges nearby lines; too fine a grid increases computation and memory. Multiple lines appear as multiple peaks; thresholding and non-maximum suppression are needed. (The original formula uses θ as normal direction and ρ as signed distance from the origin.)

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
