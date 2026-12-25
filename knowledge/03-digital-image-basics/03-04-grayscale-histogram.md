# 03-04 · 灰度直方图：定义、性质与作用 / Grayscale Histogram: Definition, Properties, and Uses

[← 第3章 数字图像基础](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 03 — 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

**Tags / 标签：** `histogram` · `statistics` · `definition`

> **Formula / 公式：** `p(r_k) = n_k / N,  Σ_k p(r_k) = 1`

## 中文

- 灰度直方图 h(r_k) = n_k：统计图像中灰度级 r_k 出现的像素个数 n_k；归一化直方图 p(r_k)=n_k/N，可看作灰度概率分布。
- 横轴是灰度级，纵轴是频数或频率。它反映整体灰度分布：峰的位置看亮度，分布宽度看对比度，双峰可用于分前景/背景。
- 性质：① 只反映灰度统计，不保留像素位置信息（多对一，直方图相同图像未必相同）；② 所有灰度频数之和为总像素数（归一化后为 1）；③ 不重叠区域的直方图具有可加性；④ 整幅图平移不会改变直方图。
- 用途：判断图像亮度范围与对比度、指导灰度变换/直方图均衡化、辅助选择阈值（双峰谷底、Otsu）、计算平均灰度和图像增强效果评价。

## English

- The grayscale histogram h(r_k)=n_k counts pixels with gray level r_k. A normalized histogram p(r_k)=n_k/N is an empirical gray-level probability distribution.
- The horizontal axis is gray level and the vertical axis is count or relative frequency. It shows the overall gray distribution: peak location suggests brightness, spread suggests contrast, and two peaks can separate foreground from background.
- Properties: (1) it contains counts only, no spatial information—many images can share one histogram; (2) counts sum to the number of pixels (normalized sum = 1); (3) histograms of disjoint regions add; (4) a pure translation of an image does not change its histogram.
- Uses: assess brightness range and contrast, guide gray transformation or equalization, choose thresholds (bimodal valley, Otsu), compute mean intensity, and evaluate enhancement.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
