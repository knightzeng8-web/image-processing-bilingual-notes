# 05-02 · 边缘检测的基本概念与四步 / Edge Detection: Basic Concepts and Four Steps

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `segmentation` · `edges` · `derivative`

## 中文

- 边缘是图像上灰度发生显著突变的位置（灰度剖面的一阶导数极值或二阶导数过零处）。边缘的幅值表示反差强弱，梯度方向给出边缘法线方向，边缘本身垂直于梯度。
- 边缘检测四步：①滤波（抑制噪声）；②增强（突出灰度显著变化）；③检测（用梯度幅值阈值或零交叉判定边缘点）；④定位（确定边缘精确位置/方向，必要时细化和连接）。
- 一阶微分（梯度）有方向，能同时给幅值和方向，但边缘较宽时定位不够精确；二阶微分（拉普拉斯）各向同性、对细线和孤立点敏感、定位更准，但对噪声更敏感，常需先平滑。
- 梯度向量：Gx=∂f/∂x，Gy=∂f/∂y；幅值常用 G=√(Gx²+Gy²) 或 |Gx|+|Gy| 近似；方向 θ=atan2(Gy,Gx)。只有幅值超过阈值的点才判为边缘。

## English

- An edge is a location with significant intensity change—a local extremum of the first derivative or a zero crossing of the second derivative along the intensity profile. Its strength is the contrast; the gradient direction is normal to the edge and gives edge orientation when rotated by 90°.
- Four steps: (1) filtering to suppress noise; (2) enhancement to emphasize significant gray changes; (3) detection by thresholding gradient magnitude or finding zero crossings; (4) localization of exact position/orientation, with thinning and linking if needed.
- First derivatives (gradients) are directional and give both magnitude and direction, but may localize wide edges poorly. Second-derivative Laplacian is isotropic, sensitive to fine lines and isolated points, and localizes more precisely, but is more noise-sensitive and often needs prior smoothing.
- Gradient: Gx=∂f/∂x, Gy=∂f/∂y; magnitude G=√(Gx²+Gy²) or cheaper |Gx|+|Gy|; direction θ=atan2(Gy,Gx). Mark only pixels whose magnitude exceeds a threshold.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
