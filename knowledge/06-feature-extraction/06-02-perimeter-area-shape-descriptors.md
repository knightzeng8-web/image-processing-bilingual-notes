# 06-02 · 周长、面积与常用形状描述子 / Perimeter, Area, and Common Shape Descriptors

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `geometry` · `shape`

> **Formula / 公式：** `circularity = 4πA/P²;  rectangularity = A/A_MBR;  eccentricity = √(1−b²/a²)`

## 中文

- 面积 A：前景像素个数（或按标定换算物理面积）；周长 P：边界长度，可用边界像素计数（4 邻接 P=Ne；8 邻接 P=Ne+√2·No）或链码计算，不同口径数值略有差异。
- 矩形度（矩形拟合因子）：A 与其最小外接矩形面积之比，或连通域面积/外接框面积（也称填充度 extent）；细长矩形的矩形度也可接近 1，不能单凭它判细长。
- 长宽比：外接矩形长边与短边之比（或宽高比 w/h），描述细长程度，对旋转敏感，需用旋转外接矩形/主轴方向。
- 圆形度：4πA/P²，圆为 1，形状越复杂、边界越曲折越小；正方形约 π/4≈0.785。偏心率：等效椭圆 e=√(1−b²/a²)，圆为 0，越细长越接近 1；也常用长短轴之比、主轴平方根比。
- 实心度 solidity = 面积/凸包面积，反映边界凹陷/凸起；还有细长比=长轴/短轴、方向、欧拉数等。选择特征要与任务相关：细长绝缘子适合长宽比/细长比/偏心率。

## English

- Area A is the number of foreground pixels (convert with calibration if physical units are needed). Perimeter P is boundary length: pixel counting gives P=Ne for 4-connected boundary and P=Ne+√2·No for 8-connected/chain-code length; definitions differ slightly.
- Rectangularity (rectangle fit) is area divided by the minimum bounding rectangle area; a related extent/fill ratio divides area by the axis-aligned bounding-box area. A thin solid rectangle can still have rectangularity near 1, so it alone cannot tell whether an object is elongated.
- Aspect ratio is long side divided by short side (or width/height) of the bounding rectangle. It measures elongation but is rotation-sensitive unless a minimum-area/rotated bounding box or principal-axis ratio is used.
- Circularity = 4πA/P²: 1 for a circle and smaller for complex or rough boundaries; a square gives π/4≈0.785. Eccentricity of the equivalent ellipse e=√(1−b²/a²): 0 for a circle and approaching 1 for elongated shapes. Axis ratio b/a is also used.
- Solidity = area / convex-hull area measures concavity. Other descriptors include elongation = major/minor axis, orientation, Euler number. Choose task-relevant features: elongated insulators favor aspect/elongation/eccentricity.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
