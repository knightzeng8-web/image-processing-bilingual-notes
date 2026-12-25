# 04-04 · 空间滤波：卷积、平滑与锐化 / Spatial Filtering: Convolution, Smoothing, and Sharpening

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `filtering` · `convolution` · `median` · `sharpening`

> **Formula / 公式：** `g(x,y) = ΣΣ w(s,t)·f(x+s,y+t);  mean/Gaussian = low-pass;  Laplacian/unsharp = high-pass`

## 中文

- 模板（卷积核/邻域）在图像上滑动，把核系数与对应像素值逐项相乘再求和，结果赋给模板中心位置。用于卷积前需将核旋转 180°；相关与卷积在核对称时相同。核通常归一化，避免改变整体亮度。
- 平滑（低通）：均值滤波把邻域像素求平均，简单快速但会模糊边缘；高斯滤波按距离加权（越近权重越大），更符合噪声统计；平滑能降低随机噪声，但会损失细节与边缘。
- 中值滤波：非线性滤波，以窗口内像素的中值替代中心值；对椒盐噪声（脉冲噪声）非常有效，且比线性均值更能保留边缘，但计算量较大、对高斯噪声不如均值。
- 锐化（高通）：用梯度/拉普拉斯或非锐化掩模增强灰度突变与边缘，突出细节；但会放大噪声，常需先平滑；模板系数和为零时平坦区不变。滤波时还要注意边界填充（零、复制、反射）。

## English

- A mask/kernel slides over the image. Multiply its coefficients by the covered pixel values, sum them, and assign the result to the center pixel. True convolution rotates the kernel by 180°; correlation and convolution coincide for symmetric kernels. Kernels are usually normalized to preserve mean brightness.
- Smoothing (low-pass): mean filtering averages the neighborhood—simple and fast but blurs edges. Gaussian filtering weights neighbors by distance, closer pixels more, and matches typical noise models. Smoothing reduces random noise at the cost of fine detail and edge sharpness.
- Median filtering is nonlinear: replace the center by the median in a window. It is very effective against salt-and-pepper impulses and preserves edges better than a linear mean, but costs more computation and is less effective on Gaussian noise.
- Sharpening (high-pass): gradient, Laplacian, or unsharp masking enhances gradients and edges to reveal detail, but amplifies noise, so smoothing is often applied first. A zero-sum kernel leaves flat regions unchanged. Mind boundary padding (zero, replicate, reflect).

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
