# 03-05 · 图像质量评价：MSE、PSNR 与 SSIM / Image Quality Assessment: MSE, PSNR, and SSIM

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `quality` · `mse` · `psnr` · `ssim` · `formula`

> **Formula / 公式：** `MSE = (1/MN)ΣΣ[I(x,y)−K(x,y)]²;  PSNR = 10·log10(MAX²/MSE)`

## 中文

- 评价分主观（人眼评分）与客观（用参考图或统计模型计算）两类。客观指标有全参考、半参考和无参考。
- 均方误差 MSE：对两图逐像素差的平方取平均。MSE 越小，两图越接近；PSNR 由 MSE 定义，单位 dB，越大越好。
- 峰值信噪比：PSNR = 10 log10(MAX²/MSE)（dB），MAX 为最大可能灰度值（8 位图常取 255）。同一峰值和参考图下，MSE 越小 PSNR 越高。
- 结构相似性 SSIM 从亮度、对比度、结构三方面比较，取值[-1,1] 或 [0,1]，越接近 1 越好；更接近人眼感受。MSE/PSNR 逐像素误差大，可能与人眼主观感受不一致。

## English

- Image quality is assessed subjectively (human scores) or objectively (reference-based or blind/statistical). Objective measures include full-reference, reduced-reference, and no-reference methods.
- Mean squared error: average squared per-pixel difference between a test image and a reference. Smaller MSE means closer images. PSNR is defined from MSE in decibels; larger is better.
- Peak signal-to-noise ratio: PSNR = 10 log10(MAX²/MSE) dB, where MAX is the maximum possible intensity (255 for 8-bit images). With the same peak and reference, lower MSE gives higher PSNR.
- Structural similarity SSIM compares luminance, contrast, and structure; it lies in [−1,1] or [0,1] and is better when closer to 1. It better matches human perception, whereas MSE/PSNR measure pixel errors and may disagree with perceived quality.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
