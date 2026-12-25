# 07-01 · 图像匹配的目的、类别与基本思想 / Image Matching: Purpose, Categories, and Basic Idea

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `template-matching` · `overview`

## 中文

- 图像匹配的目的：在两幅图像之间找出对应点、对应区域或共同景物；可确定目标位置、估计位移/几何变换，或在大搜索图中定位给定模板。应用包括工业定位、立体视觉、图像配准、拼接、运动跟踪。
- 按比对对象分三大类：①基于灰度相关——直接比较像素灰度；②基于变换域——比较傅里叶/相位等变换系数；③基于特征相关——先提取角点、边缘、SIFT/ORB 等特征，再比较描述子。
- 基于灰度相关的模板匹配：给定小模板 T 和搜索图 S，把模板在图上逐像素滑动，在每个位置计算一个相似度或误差测度；误差型取最小、相关型取最大，对应极值的位置即最佳匹配。
- 匹配一般流程：准备模板、确定搜索范围（可用金字塔/预测缩小搜索区）→ 逐个候选窗口计算匹配测度 → 取极值并定位 → 必要时做亚像素精化。基本滑窗法计算量约为候选位置数×模板像素数。

## English

- Purpose of image matching: find corresponding points, regions, or common objects between two images; determine target location, estimate displacement/geometric transformation, or locate a known template inside a larger search image. Applications: industrial localization, stereo vision, image registration, stitching, motion tracking.
- Three categories by what is compared: gray-level correlation compares pixel intensities directly; transform-domain matching compares Fourier/phase or other coefficients; feature-based matching extracts corners, edges, SIFT/ORB features and compares descriptors.
- Gray-level template matching: place a small template T on a search image S and slide it pixel by pixel. At each position compute an error or similarity measure; error is minimized or similarity maximized. The best position is the extremum.
- Typical process: prepare the template and search region (possibly narrowed by a pyramid or prediction) → evaluate the measure for candidate windows → take the extremum and locate the match → optionally refine to subpixel. Brute-force cost is roughly number of windows × pixels per template.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
