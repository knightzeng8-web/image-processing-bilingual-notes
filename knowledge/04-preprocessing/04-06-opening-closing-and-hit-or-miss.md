# 04-06 · 开运算、闭运算与击中—击不中变换 / Opening, Closing, and Hit-or-Miss Transform

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `morphology` · `opening` · `closing` · `calculation`

> **Formula / 公式：** `Opening: A∘B = (A⊖B)⊕B;  Closing: A•B = (A⊕B)⊖B`

## 中文

- 开运算 = 先腐蚀后膨胀：A∘B=(A⊖B)⊕B。它能去掉比 SE 小的前景亮斑、细小毛刺，断开细小连接，使轮廓更光滑，同时大体保持目标面积。
- 闭运算 = 先膨胀后腐蚀：A•B=(A⊕B)⊖B。它能填平小孔、小缺口和窄缝，连接相邻目标，使边界平滑，大体保持面积。
- 基本性质：开、闭都属于组合形态学运算；不是可逆运算；开运算具有反扩张性（结果⊆原图），闭运算具有扩张性（原图⊆结果）；开、闭均幂等（重复一次不再变化），并随原图递增。
- 选择：去外部小白点用开运算，填内部小黑孔用闭运算；SE 过大会删除真实小目标或把相邻物体粘连。击中—击不中变换用一对不相交 SE（前景 hit、背景 miss）精确检测特定形状的位置（如端点、角点），是细化/骨架化及形状匹配的基础。

## English

- Opening = erosion followed by dilation: A∘B=(A⊖B)⊕B. It removes foreground specks and thin protrusions smaller than the SE and breaks narrow bridges, smoothing contours while largely preserving area.
- Closing = dilation followed by erosion: A•B=(A⊕B)⊖B. It fills small dark holes, notches, and narrow gaps, joins nearby objects, and smooths boundaries while largely preserving area.
- Properties: opening and closing are compound morphological operations and not reversible. Opening is anti-extensive (result ⊆ original), closing is extensive (original ⊆ result); both are idempotent (repeating has no further effect) and increasing.
- Use opening to remove small white dots outside objects and closing to fill small black holes inside them. Excessively large SEs can delete genuine small objects or merge neighboring objects. Hit-or-miss uses a pair of disjoint SEs (foreground hit, background miss) to locate a specific shape such as endpoints or corners; it underlies thinning/skeletonization and shape detection.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
