# 01-02 · 数字图像的类型与存储格式 / Digital Image Types and Storage Formats

[← 第1章 数字图像处理概述](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 01 — 第1章 数字图像处理概述 / Ch.1 · Overview of Digital Image Processing

**Tags / 标签：** `types` · `formats` · `bit-depth`

> **Formula / 公式：** `Gray levels: L = 2^b; RGB with 8 bits per channel: 24 bits/pixel`

## 中文

- 二值图像：每像素 1 位（0 或 1），用于前景/背景掩膜。灰度图像：每像素记录亮度，常用 8 位、256 级。
- RGB 真彩色图像：每像素有 R、G、B 三个分量，各 8 位时共 24 位，可表示 2^24 种颜色。索引图像：像素存的是调色板索引，显示时查到对应颜色。
- 常见格式：BMP 结构简单、通常不压缩；JPEG 有损压缩（DCT + 量化），压缩率高但反复编辑会累积失真；PNG 无损压缩，适合保存线条图和掩膜；TIFF 灵活，可按需要采用无损或有损方案。
- 位深度决定幅值量化精度；增加位深不能恢复采样阶段已经丢失的空间细节。

## English

- A binary image uses one bit per pixel (0 or 1), typically as a foreground/background mask. A grayscale image stores brightness per pixel, commonly with 8 bits and 256 levels.
- An RGB true-color image stores three R, G, and B components per pixel; at 8 bits each this is 24 bits, giving 2^24 possible colors. An indexed image stores palette indices that map to a color table at display time.
- Common formats: BMP is simple and usually uncompressed; JPEG uses lossy DCT-plus-quantization compression and can accumulate artifacts after repeated edits; PNG is lossless, good for line art and masks; TIFF is flexible and can be lossless or lossy.
- Bit depth controls amplitude precision. Increasing bit depth cannot restore spatial detail already lost during sampling.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
