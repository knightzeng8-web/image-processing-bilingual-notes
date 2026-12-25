# 03-01 · 采样、量化与位深度 / Sampling, Quantization, and Bit Depth

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `digitization` · `resolution` · `bit-depth`

> **Formula / 公式：** `L = 2^b;  8-bit grayscale: L = 256`

## 中文

- 采样决定在空间上取多少个点（像素网格多密）；量化决定每个采样点的幅值用多少个离散等级表示。
- 空间分辨率不足：细节丢失、锯齿、摩尔纹/混叠；灰度（量化）分辨率不足：平滑区域出现阶梯状假轮廓。
- 位深度 b 位 → 灰度级 L = 2^b。8 位有 256 级，10 位有 1024 级，12 位有 4096 级；每增加 1 位，等级数翻倍。
- 采样与量化相互独立：提高位深度只能改善幅值精度，不能补回采样丢失的空间细节；反之亦然。

## English

- Sampling determines how many points are taken in space (how dense the pixel grid is). Quantization determines how many discrete levels represent the amplitude at each sample.
- Insufficient spatial resolution loses detail and causes jagged edges, moiré patterns, or aliasing. Insufficient gray-level resolution causes stepped false contours in smooth regions.
- Bit depth b gives L = 2^b gray levels: 8 bits → 256 levels, 10 bits → 1024, 12 bits → 4096. Each extra bit doubles the number of levels.
- Sampling and quantization are independent: more bit depth improves amplitude precision only and cannot restore spatial detail lost by sampling, and vice versa.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
