# 03-03 · 常用的图像距离测度 / Common Distance Measures in Digital Images

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `distance` · `formula`

> **Formula / 公式：** `d_E = √((x−s)²+(y−t)²);  d_4 = |x−s|+|y−t|;  d_8 = max(|x−s|,|y−t|)`

## 中文

- 欧氏距离：d_E(p,q) = √((x−s)² + (y−t)²)，对应直线距离，旋转不变，但开方计算量较大。
- 城市街区距离（市政距离）：d_4 = |x−s| + |y−t|，等价于只能沿上下左右移动的路径长度。
- 棋盘距离：d_8 = max(|x−s|, |y−t|)，等价于允许沿 8 个方向走一步的距离。
- 同一组坐标差 dx=3, dy=4：欧氏距离 5，城市街区距离 7，棋盘距离 4。测地距离则沿目标内部路径计算，常用于细化/骨架分析。

## English

- Euclidean distance: d_E(p,q) = √((x−s)² + (y−t)²). It is the straight-line distance and is rotation-invariant, but the square root costs more computation.
- City-block (Manhattan) distance: d_4 = |x−s| + |y−t|, equal to the path length if only horizontal/vertical moves are allowed.
- Chessboard distance: d_8 = max(|x−s|, |y−t|), equal to the number of steps when moves in all eight directions are allowed.
- For dx=3, dy=4: Euclidean = 5, city-block = 7, chessboard = 4. Geodesic distance measures the path length inside an object and is useful for skeleton analysis.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
