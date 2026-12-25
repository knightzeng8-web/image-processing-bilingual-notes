# 03-06 · 图像的点运算、代数运算与几何运算 / Point, Algebraic, and Geometric Operations on Images

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `operations` · `arithmetic` · `geometry`

## 中文

- 点运算：输出像素只由同一位置的输入像素决定，如灰度反转、阈值化、线性/非线性灰度映射（gamma、log），不改变空间位置关系。
- 代数运算（两幅同尺寸图像）：加法可用于多帧平均降噪（零均值噪声在相加时部分抵消）；减法用于运动检测/背景差分；乘法用掩膜保留感兴趣区域；除法可用于校正不均匀光照或传感器响应增益（要处理分母为零）。
- 几何运算：平移、旋转、缩放、镜像、剪切的坐标变换；正向映射把输入坐标送输出，逆向映射为每个输出像素回找输入坐标并插值，不会留下空像素。
- 二维仿射变换写成齐次坐标 3×3 矩阵，可统一平移、比例、旋转、镜像；非线性几何校正常用多项式或透视（单应）变换。坐标变换后必须用插值赋灰度值。

## English

- Point operations: the output at a pixel depends only on the input at the same pixel—negation, thresholding, linear/nonlinear gray mappings such as gamma or log. They do not move pixels.
- Algebraic operations between same-size images: addition supports multi-frame averaging for noise reduction; subtraction detects changes or moving objects via background differencing; multiplication applies a mask to keep a region; division can correct nonuniform illumination or sensor gain, taking care of zero denominators.
- Geometric operations: translation, rotation, scaling, mirroring, shearing. Forward mapping sends input coordinates to output positions; inverse mapping visits each output pixel and looks up its input coordinate, avoiding holes, then interpolates.
- A 2-D affine transform is written as a 3×3 homogeneous matrix that unifies translation, scaling, rotation, and mirroring. Nonlinear geometric correction uses polynomials or projective (homography) transforms. After moving coordinates, interpolation assigns gray values.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
