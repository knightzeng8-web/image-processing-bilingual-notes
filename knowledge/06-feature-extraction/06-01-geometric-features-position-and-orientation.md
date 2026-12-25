# 06-01 · 几何特征：质心、形心与最小二阶矩轴 / Geometric Features: Centroid, Center of Mass, and Axis of Least Second Moment

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `geometry` · `centroid` · `orientation`

> **Formula / 公式：** `x̄ = (1/N)Σx_i,  ȳ = (1/N)Σy_i;  θ minimizes E(θ)=Σ[−(x_i−x̄)sinθ+(y_i−ȳ)cosθ]²`

## 中文

- 质心/形心：对二值前景的 N 个像素等权平均，x̄=(1/N)Σx_i，ȳ=(1/N)Σy_i。二值图中“质心”（面积重心）与“形心”（几何中心）重合；彩色/灰度加权时二者可不同。
- 最小二阶矩轴：过质心作方向 θ 的直线，把所有前景点到该直线的垂直距离平方和（转动惯量）E(θ) 作为目标；使 E(θ) 最小的方向 θ 称为最小二阶矩轴，它沿目标延伸的主方向。
- 等价说法：该方向对应二阶中心矩矩阵的特征向量中，特征值较大的那个方向（像素沿此方向分散最大、到该轴的垂直散布最小）。细长目标的长轴、等效椭圆的长轴都由此确定。
- 用途：位置用质心表示、方向用最小二阶矩轴表示；可构造旋转不变特征。圆形目标的方向不唯一，长度和方向均需谨慎解释。

## English

- Centroid / center of mass: average the N foreground pixels with equal weight: x̄=(1/N)Σx_i, ȳ=(1/N)Σy_i. In a binary image the centroid (area-weighted center) and centroid “形心” (geometric center) coincide; for gray-weighted or color regions they may differ.
- Axis of least second moment: draw a line through the centroid with angle θ and sum squared perpendicular distances of all foreground pixels to it. The θ minimizing this moment E(θ) is the axis of least second moment and follows the main elongation direction.
- Equivalently it is the eigenvector of the second central-moment matrix with the larger eigenvalue: variance is greatest along this direction and perpendicular scatter is smallest. It defines the long axis of thin objects and of the equivalent ellipse.
- Uses: centroid gives position; minimum second-moment axis gives orientation; both support rotation-invariant description. For a circular object the direction is not unique.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
