# 10-02 · 车牌示例：预处理与车牌定位 / Plate Example: Preprocessing and License Plate Localization

[← 补充③ 车牌识别工程示例](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 10 — 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

**Tags / 标签：** `license-plate` · `preprocessing` · `segmentation` · `morphology`

> **Formula / 公式：** `gray stretch: g = 255·(f−min)/(max−min);  region filter: area>1500, 2<w/h<6, fill>0.25 (example parameters at 400-px scale)`

## 中文

- 预处理流程：rgb2gray 得灰度；线性灰度拉伸到 [0,255] 增强对比度；用半径约 15 的圆形结构元素做开运算，与原图求绝对差，减弱大片相似背景、突出变化/细节；取中点阈值二值化，再用 Canny 提取边缘。
- 形态学处理的目的：车牌字符是横向排列的短竖直笔画，先用横向长条结构元素 [5,23] 做闭运算把字符横向连成一个整块，再用开运算去细小噪点；再用更窄的 [11,6] 开运算滤除面积较大的车体连通块，保留车牌候选。核的形状与尺寸要和车牌字符排列方向、目标尺度相匹配。
- 车牌定位：对候选二值图做连通域标记（regionprops）得到外接矩形 BoundingBox、面积 Area；按面积 >1500、宽高比 w/h 在 2～6、填充度 area/(w·h)>0.25 筛选出最可能的车牌候选（若都不满足，用最大连通域兜底）。
- 定位后再用外接框从**原彩色图像**裁剪车牌（imcrop），保留原始灰度/颜色信息，避免直接使用已被闭运算填平了字符间隙的掩膜。

## English

- Preprocessing: RGB→gray; linear gray stretch to [0,255] enhances contrast; opening with a disk of radius about 15 and absolute difference from the original highlights abrupt/detail changes and suppresses large uniform areas; midpoint threshold produces a binary image, then Canny gives edges.
- Morphology: plate characters form a horizontal row of vertical strokes. A horizontal rectangle SE [5,23] closes gaps so characters merge into one block; opening removes small noise; a narrower SE [11,6] then removes larger car-body components. SE shape and size should match character layout and target scale.
- Localization: compute connected components with regionprops (BoundingBox, Area). The example keeps candidates with area>1500, aspect ratio w/h between 2 and 6, and fill ratio area/(w·h)>0.25, choosing the largest valid one; if none passes, fall back to the largest component.
- After localization, crop the plate from the original image (imcrop) using the bounding rectangle. This keeps original intensities and avoids using the closed mask in which character gaps were filled.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
