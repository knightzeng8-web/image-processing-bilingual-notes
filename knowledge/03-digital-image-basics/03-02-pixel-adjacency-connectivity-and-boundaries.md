# 03-02 · 像素的邻域、邻接性与连通性 / Pixel Neighborhoods, Adjacency, Connectivity, and Boundaries

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `pixels` · `topology` · `definition`

> **Formula / 公式：** `N4(x,y) = {(x±1,y),(x,y±1)};  N8 = N4 ∪ ND`

## 中文

- 对像素 p=(x,y)：4 邻域 N4 是上下左右四个相邻像素；对角邻域 ND 是四个对角像素；8 邻域 N8 = N4 ∪ ND。
- 4 邻接：q ∈ N4(p)；8 邻接：q ∈ N8(p)。混合（m）邻接：q ∈ N4(p)，或 q ∈ ND(p) 且 N4(p) 与 N4(q) 的交集中没有取值为 V 的像素。
- 邻接是相对的（两像素间的关系）；连通需要存在一条由同值 V 像素组成的邻接路径。区域 R 是连通的前景集合，其边界是 R 中与背景相邻的像素集合。
- m 邻接可消除 8 邻接带来的二义性（一条 8 邻接路径可能“穿过”另一条路径的角接触），常用于边界跟踪和连通域处理。

## English

- For a pixel p=(x,y), the 4-neighborhood N4 contains the up, down, left, and right pixels; the diagonal neighborhood ND contains the four diagonal pixels; the 8-neighborhood N8 = N4 ∪ ND.
- Two pixels with values from V are 4-adjacent if q ∈ N4(p), 8-adjacent if q ∈ N8(p). Mixed (m-)adjacent if q ∈ N4(p), or q ∈ ND(p) and N4(p) ∩ N4(q) contains no pixel with value in V.
- Adjacency relates a pair of pixels; connectivity means there exists a path of adjacent pixels of the same value V. A region is a connected foreground set; its boundary consists of region pixels adjacent to the background.
- Mixed adjacency removes ambiguities of 8-connectivity, where two 8-connected paths can meet through a corner. It is useful for boundary tracking and connected-component processing.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
