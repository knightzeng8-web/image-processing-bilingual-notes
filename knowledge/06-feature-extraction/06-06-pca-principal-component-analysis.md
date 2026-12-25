# 06-06 · 主成分分析 PCA 与 KL 变换 / Principal Component Analysis (PCA) and the K-L Transform

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `pca` · `calculation` · `formula`

> **Formula / 公式：** `1) center X_c=X−mean; 2) C=(1/(N−1))X_cᵀX_c; 3) Cw=λw; 4) sort λ↓; 5) contribution=λ_i/Σλ; project Z=X_cW_k`

## 中文

- PCA（主成分分析，又称 K-L 变换/霍特林变换）：通过正交线性变换把原来相关的 d 维特征变成互不相关的主成分，按方差从大到小排序。用少数主成分保留大部分方差，从而降维、去相关、抑制冗余和噪声。
- 计算步骤（样本按行，N 个样本、d 个特征）：① 对每一列去均值（中心化）得到 Xc；② 求协方差矩阵 C=(1/(N−1))XcᵀXc（也可用 1/N，按题目口径）；③ 求 C 的特征值 λ 和单位正交特征向量 w，按 λ 降序排列；④ 计算贡献率 λ_i/Σλ_j 和累计贡献率，取首次达到阈值（如 85%/90%/95%）的最小 k；⑤ 取前 k 个特征向量组成矩阵 W（d×k），投影 Z=Xc·W，得到 N×k 主成分得分。
- 几何解释：第一主成分是数据方差最大的方向，第二主成分与第一正交且方差次大，依此类推；PCA 在最小均方重建误差意义下是最优的线性降维。特征值之和=协方差矩阵的迹（总方差），可用于验算。
- 注意：PCA 是无监督的，不使用类别标签；方差最大的方向不一定最有利于分类（若判别信息在低方差方向，降维会损失它）。PCA 对量纲敏感，通常先标准化。若用于模式识别需要判别力，可考虑有监督的分离判据/LDA。

## English

- PCA (principal component analysis), also called the Karhunen–Loève (K-L) or Hotelling transform, applies an orthogonal linear transform that turns correlated features into uncorrelated principal components ordered by variance. Keeping a few components preserves most variance, reduces dimensionality, decorrelates features, and suppresses redundancy/noise.
- Steps with samples as rows (N samples × d features): (1) subtract the mean of each column to obtain Xc; (2) covariance C=(1/(N−1))XcᵀXc (1/N is used in some conventions); (3) find eigenvalues λ and unit orthonormal eigenvectors w, sort λ descending; (4) compute contribution λ_i/Σλ_j and cumulative contribution, choose the smallest k reaching a threshold (e.g., 85%, 90%, 95%); (5) form W (d×k) from the first k eigenvectors and project Z=Xc·W to get N×k scores.
- Geometry: the first PC is the direction of maximum data variance, the second is orthogonal to it with the next-largest variance, and so on. PCA is the optimal linear dimensionality reduction in the least-squares reconstruction sense. The sum of eigenvalues equals the trace of C (total variance), a useful check.
- Caveats: PCA is unsupervised and ignores class labels; maximum-variance directions are not necessarily best for classification—discriminative information in low-variance directions may be lost. It is sensitive to units, so standardize; for classification, supervised separability criteria or LDA may help.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
