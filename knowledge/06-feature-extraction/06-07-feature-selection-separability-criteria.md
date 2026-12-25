# 06-07 · 基于分离判据的特征选择：PCA 与有监督判据的区别 / Feature Selection by Separability Criteria: PCA vs Supervised Criteria

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `selection` · `separability` · `pca`

> **Formula / 公式：** `J = tr(S_b) / tr(S_w); larger J = better separability; S_b = between-class scatter, S_w = within-class scatter`

## 中文

- 特征选择/提取目标：从原始特征中找出最有利于分类的一组特征或变换。好的特征应使同类样本尽量聚集（类内离散度 S_w 小）、不同类中心尽量分开（类间离散度 S_b 大）。
- 分离判据：类内散布矩阵 S_w 衡量样本围绕各自类均值的波动，类间散布矩阵 S_b 衡量各类均值围绕总均值的分散。常用 `J = tr(S_b)/tr(S_w)`（或 det 比）。J 越大，说明相对于类内波动，各类中心分得越开，特征的分离能力越强。
- PCA 与分离判据的区别：PCA 不使用类别标签、按总体方差最大化来降维，适合压缩、去相关、去噪；分离判据使用类别标签，直接评价/选择对分类最有利的特征（有监督），适合模式识别。
- 二者可结合：先用 PCA 降维，再用分离判据选择子集；风险是 PCA 可能丢掉低方差但判别性强的方向。若发现 PCA 降维后分类变差，可改用 LDA（有监督投影）或基于判据的选择。

## English

- Goal of feature selection/extraction: find feature subsets or transforms most useful for classification. Good features make samples of the same class cluster (small within-class scatter S_w) and different class means far apart (large between-class scatter S_b).
- Separability criterion: S_w measures spread of samples around their own class means; S_b measures spread of class means around the overall mean. A common score is J=tr(S_b)/tr(S_w) (or a determinant ratio). Larger J means class centers are better separated relative to within-class spread, so the feature set is more discriminative.
- PCA vs separability: PCA ignores labels and maximizes total variance for compression, decorrelation, denoising. A separability criterion uses labels to evaluate/select features for classification (supervised), suited to pattern recognition.
- They can be combined: PCA first, then separability-based selection. Risk: PCA may discard low-variance but highly discriminative directions. If classification degrades after PCA, use supervised LDA or criterion-based selection instead.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
