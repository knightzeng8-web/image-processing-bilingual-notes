# 01-01 · 数字图像与图像数字化 / Digital Image and Digitization

[← 第1章 数字图像处理概述](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 01 — 第1章 数字图像处理概述 / Ch.1 · Overview of Digital Image Processing

**Tags / 标签：** `fundamentals` · `definition`

> **Formula / 公式：** `f(x, y) is sampled on a grid, and its amplitude is quantized; L = 2^b`

## 中文

- 图像是二维函数 f(x, y)：x、y 是空间坐标，函数值表示该点的亮度、灰度或强度。计算机中的数字图像在空间和幅值上都离散。
- 数字化分两步：采样把连续空间离散成像素网格；量化把连续幅值离散成有限个灰度级。
- 采样不足会产生马赛克、锯齿、摩尔纹等混叠现象；量化不足会使平滑渐变出现假轮廓（色阶断层）。
- 像素是数字图像的基本单元，其幅值位数称为位深度（bit depth），b 位可表示 L = 2^b 个灰度级。

## English

- An image is a two-dimensional function f(x, y): x and y are spatial coordinates, and the function value is the brightness, gray level, or intensity at that point. A digital image is discrete in both space and amplitude.
- Digitization has two steps: sampling discretizes the spatial domain into a pixel grid; quantization discretizes the continuous amplitude into a finite set of gray levels.
- Insufficient sampling causes aliasing such as blockiness, jagged edges, and moiré patterns; insufficient quantization produces false contours (banding) in smooth gradients.
- A pixel is the basic unit of a digital image. Its amplitude precision is called bit depth; b bits give L = 2^b gray levels.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
