# 06-04 · 颜色模型与颜色特征 / Color Models and Color Features

[← 第8章 图像特征提取与选择](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 06 — 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

**Tags / 标签：** `features` · `color` · `rgb` · `hsi`

> **Formula / 公式：** `CMY: C=1−R, M=1−G, Y=1−B (on [0,1]);  I=(R+G+B)/3;  S=1−3·min(R,G,B)/(R+G+B)`

## 中文

- RGB 加色模型：红、绿、蓝三基色相加，适用于显示器/相机；CMY 减色模型：青、品红、黄由白光减去相应基色，打印用，常加 K 黑；在[0,1] 上 C=1−R，M=1−G，Y=1−B。
- HSI：色相 H（颜色种类/角度）、饱和度 S（纯度）、亮度 I（明暗）。它把亮度与色度分离，便于单独调整亮度/颜色；RGB→HSI：I=(R+G+B)/3，S=1−3 min(R,G,B)/(R+G+B)，H 由 RGB 关系求得。
- 颜色直方图：统计各颜色区间像素数，计算快、对轻微几何变化不敏感，但丢失空间位置；常分箱统计 HSV/HSI 或量化 RGB；高维易稀疏。
- 颜色矩：每通道的一阶矩（均值）、二阶中心矩（标准差）、三阶中心矩（偏度），通常共 9 个特征，紧凑但表达能力有限；颜色聚合向量 CCV：把每种颜色像素按连通区域大小分成聚合/非聚合像素对，能区分大块同色和零散斑点；颜色相关图统计不同距离的颜色对。

## English

- RGB is additive: red, green, and blue lights add, used by displays and cameras. CMY is subtractive: cyan, magenta, yellow subtract colors from white, used in printing, often with a black K channel. On [0,1], C=1−R, M=1−G, Y=1−B.
- HSI separates hue H (color type/angle), saturation S (purity), and intensity I (brightness). This allows changing lightness or chroma purposefully. For RGB in [0,1]: I=(R+G+B)/3, S=1−3·min(R,G,B)/(R+G+B); H follows from the RGB geometry.
- Color histogram counts pixels in color bins. It is fast and fairly insensitive to small geometric changes, but discards spatial location; HSV/HSI histograms or quantized RGB are common, yet high-dimensional histograms become sparse.
- Color moments: mean, standard deviation, and third central moment (skewness) per channel—about 9 features, compact but limited. Color coherence vector (CCV) splits each color's pixels into coherent regions (large connected patches) and incoherent pixels, distinguishing big uniform areas from scattered noise. Color correlograms count color pairs at given distances.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
