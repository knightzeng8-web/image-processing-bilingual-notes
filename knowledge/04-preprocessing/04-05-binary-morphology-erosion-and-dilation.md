# 04-05 · 二值形态学：腐蚀与膨胀 / Binary Morphology: Erosion and Dilation

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `morphology` · `erosion` · `dilation` · `calculation`

> **Formula / 公式：** `Erosion: A⊖B = {z | B_z ⊆ A};  Dilation: A⊕B = {z | (B̂)_z ∩ A ≠ ∅}`

## 中文

- 结构元素（SE）B 是一个定义了原点的小集合（常为 3×3 全 1、十字、矩形、圆盘等），在图像上滑动。约定白色/1 为前景。
- 腐蚀 A⊖B = {z | B 平移 z 后完全包含在 A 中}：把结构元素中心对准像素，当且仅当 B 的所有有效位置都落在前景 1 上，输出才为 1；否则为 0。效果：前景收缩、消除小的亮斑和细毛刺、断开细小连接。
- 膨胀 A⊕B = {z | B 关于原点反射后平移 z 与 A 有交集}：结构元素覆盖范围内只要碰到至少一个前景 1，输出即为 1；对对称 SE 不需考虑反射。效果：前景扩张、填充小孔和小凹槽、连接邻近目标。
- 计算要点：题目通常默认 SE 中心为原点、图外补 0；注意有些 SE 不对称，膨胀要用其反射。灰度形态学把“全 1/至少一个 1”换成取最小值/最大值：腐蚀取 SE 邻域最小灰度，膨胀取最大灰度。

## English

- A structuring element (SE) B is a small set with a defined origin—often a 3×3 all-ones square, a cross, a rectangle, or a disk—that slides over the image. Take white/1 as foreground.
- Erosion A⊖B = {z | the translate B_z is entirely contained in A}. Align the SE origin with a pixel: the output is 1 only if every active SE position hits foreground 1; otherwise 0. Effects: shrink foreground, remove small bright specks and thin protrusions, break narrow bridges.
- Dilation A⊕B = {z | the reflected SE shifted by z intersects A}. Output 1 if the SE footprint hits at least one foreground pixel; for symmetric SEs reflection is irrelevant. Effects: enlarge foreground, fill small holes and gaps, join nearby objects.
- Calculation conventions: SE origin at its center by default and zero padding outside the image; for asymmetric SEs dilation must use the reflected SE. Grayscale morphology replaces all-ones/exists-one with min/max: erosion takes the local minimum over the SE, dilation the local maximum.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
