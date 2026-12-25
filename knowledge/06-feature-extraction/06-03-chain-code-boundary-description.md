# 06-03 · 链码与边界形状参数 / Chain Code and Boundary Shape Parameters

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `chain-code` · `boundary` · `formula`

> **Formula / 公式：** `8-direction chain code: P ≈ Ne + √2·No;  circularity = 4πA/P²`

## 中文

- 链码：从选定起点沿边界顺时针（或逆时针）移动，每走一步记录方向编号。4 方向链码用 0,1,2,3 四个方向；8 方向链码用 0~7 八个方向（水平/垂直步长 1，对角步长 √2）。
- 边界链码表示：起点坐标 + 方向串。为了旋转/尺度/起点无关，可做微分链码（相邻方向差）、归一化（循环移位使字典序最小）、重采样；起点不同码串不同但闭合形状相同。
- 由 8 方向链码算周长：p = Ne + √2·No，其中 Ne 是偶数步（水平/垂直）的步数，No 是奇数步（对角）的步数。注意链码周长对斜线近似偏长，导致圆形度可能高估。
- 由链码还可算面积（鞋带公式/多边形面积）、方向、凸包、矩形度和圆形度等。链码是边界描述符，适合压缩存储和形状匹配；对噪声/边界微小抖动敏感，通常先平滑边界。

## English

- Chain code: starting from a chosen boundary point and walking clockwise or counterclockwise, record the direction number of each unit step. A 4-direction code uses 0–3; an 8-direction code uses 0–7 with unit horizontal/vertical steps and diagonal steps of √2.
- Boundary representation = starting point plus direction string. For rotation/scale/start-point invariance one can use differential chain code (direction differences), normalization (cyclic shift to lexicographically smallest), or resampling. Different starts give different strings for the same closed shape.
- Perimeter from an 8-direction chain code: p = Ne + √2·No, where Ne counts even-direction (horizontal/vertical) steps and No counts odd diagonal steps. Diagonal length is approximated by √2, which tends to overestimate slanted boundaries and can inflate circularity.
- Chain codes also allow area via the shoelace formula, direction, convex hull, rectangularity, circularity. They are compact boundary descriptors useful for shape matching, but sensitive to noise; smooth the boundary before coding if needed.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
