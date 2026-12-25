# 04-03 · 图像几何变换与灰度插值 / Geometric Transformations and Gray-Level Interpolation

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `geometry` · `interpolation` · `formula`

> **Formula / 公式：** `nearest: 1 point; bilinear: 4 neighbors; bicubic: 16 neighbors`

## 中文

- 基本几何变换：平移（每点加 tx,ty）、旋转（绕原点/指定中心旋转 θ）、比例缩放（x、y 各乘比例）、镜像（水平/垂直/对角翻转）、剪切。任意仿射变换可用齐次坐标矩阵统一表示，并可按顺序复合。
- 坐标变换后输出像素常落在非整数位置，需灰度插值。最近邻插值取最近的一个输入像素，最快、能保留原灰度、但产生锯齿/块状；双线性用周围 4 点按距离加权平均，较平滑但可能模糊边缘；双三次用周围 16 点三次多项式，更细腻但计算量最大。
- 工程实现用逆映射：遍历每个输出像素，反变换求输入坐标，再做插值，避免正向映射产生空洞。
- 任意角度旋转会影响图像质量：重采样会模糊或产生锯齿、画布不足会裁掉角部、多次旋转会累积误差。旋转 90°/180°/270°（镜像同理）可只重排像素、不插值；对分割标签图应使用最近邻，不能平均类别编号。

## English

- Basic geometric transforms: translation adds (tx,ty) to every point; rotation turns by θ about the origin or a given center; scaling multiplies x and y; mirroring flips horizontally, vertically, or diagonally; shearing slants axes. Affine transforms compose in homogeneous coordinates.
- After coordinate transformation, output pixels often fall at noninteger positions and need gray-level interpolation. Nearest neighbor uses the single closest input pixel: fastest, preserves original values, but creates jaggies/blockiness. Bilinear interpolation weights four neighbors by distance: smoother but can blur edges. Bicubic uses 16 neighbors and cubic polynomials: sharper detail at the highest cost.
- Implement inverse mapping: visit every output pixel, inverse-transform to input coordinates, and interpolate there. This avoids holes that forward mapping can leave.
- Arbitrary-angle rotation can degrade quality: resampling blurs or aliases, a small canvas crops corners, repeated rotations accumulate error. Rotations by 90°/180°/270° and reflections can rearrange pixels without interpolation. For label images always use nearest neighbor, because averaging class numbers is meaningless.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
