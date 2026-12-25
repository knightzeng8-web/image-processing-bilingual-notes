# 06-05 · 纹理特征与灰度共生矩阵 / Texture Features and Gray-Level Co-occurrence Matrix

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `texture` · `glcm` · `formula`

> **Formula / 公式：** `Contrast=Σ(i−j)²p_ij; Energy=Σp_ij²; Entropy=−Σp_ij·log p_ij; Homogeneity=Σ p_ij/(1+|i−j|)`

## 中文

- 纹理：像素灰度在空间上的排列规律，反映表面粗糙度、方向性、周期性等。常用统计、结构、频谱方法描述。
- 灰度共生矩阵 GLCM：给定方向 θ 和距离 d，统计图像中灰度 i 的像素与沿该方向相距 d 的灰度 j 像素成对出现的次数（或联合概率 P(i,j|d,θ)）。它是关于图像二阶统计量的矩阵，再从中提取标量纹理特征。
- 常用特征：反差/对比度 f=Σ(i−j)²P(i,j)（邻域灰度差异大→大）；能量/角二阶矩 ΣP²（概率集中→大）；熵 −ΣP log P（分布越无规→大）；均匀度/反差分矩 Σ P/(1+|i−j|)（灰度接近→大）；相关性衡量灰度线性相关；还有前三项及逆差矩等。
- 注意：P 要做归一化使和为 1；GLCM 随方向、距离、灰度级量化数而变，一般对多个方向和距离计算求平均得到旋转不变特征。灰度—梯度共生矩阵则在同一点联合统计灰度与梯度幅值，可区分灰度相似而纹理不同的区域。

## English

- Texture is the spatial arrangement of gray levels, reflecting roughness, directionality, and periodicity. It is described by statistical, structural, or spectral methods.
- Gray-level co-occurrence matrix (GLCM): for a direction θ and offset distance d, count how often a pixel of gray i and a pixel of gray j at displacement d in that direction occur as a pair; normalize to P(i,j|d,θ). It captures second-order statistics, from which scalar texture features are extracted.
- Common features: contrast Σ(i−j)²P(i,j) (large gray differences → large); energy/angular second moment ΣP² (concentrated probabilities → large); entropy −ΣP log P (random distribution → large); homogeneity ΣP/(1+|i−j|) (similar neighbors → large); correlation measures linear gray dependence. Other statistics also exist.
- Normalize P to sum 1. The GLCM depends on direction, distance, and gray-level quantization; average over several directions/distances for rotation-robust features. The gray–gradient co-occurrence matrix jointly counts gray level and gradient magnitude at the same location, separating regions with similar mean gray but different texture.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
