# 04-02 · 对数变换、伽马变换与直方图均衡化 / Logarithmic, Gamma, and Histogram-Equalization Transforms

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `gray-transform` · `histogram` · `enhancement`

> **Formula / 公式：** `s = c·log(1+r);  s = c·r^γ;  s = T(r) = (L−1)·Σ_{j=0}^{r} p(r_j)`

## 中文

- 对数变换 s = c·log(1+r)（r 需非负）压缩高灰度、扩展低灰度，适合暗部细节增强（如傅里叶频谱显示）；缺点是亮部对比被压低。
- 伽马（幂律）变换 s = c·r^γ（常先归一化到 [0,1]）：γ<1 提亮暗部、扩展低灰度；γ>1 压暗暗部、扩展高灰度；γ=1 为恒等。显示器/相机的非线性常用伽马校正。
- 直方图均衡化：把输入直方图经累积分布函数变换 s=T(r)=(L−1)∫p_r(w)dw≈(L−1)Σp(r_j)，使输出灰度近似均匀分布。它自动、全局、无需参数，能拉开密集灰度级、提高整体对比度。
- 局限：可能把噪声一起放大、过度增强某些区域；离散灰度只能近似均匀，可能合并原有灰度级；对局部/不均匀光照与特定目标增强不如自适应、局部均衡或规定化。

## English

- Log transform s = c·log(1+r) (r nonnegative) compresses high gray levels and expands low ones, useful for dark-detail enhancement and displaying Fourier spectra; bright-region contrast is reduced.
- Gamma (power-law) transform s = c·r^γ on normalized [0,1] values: γ<1 lifts shadows and expands low intensities; γ>1 darkens shadows and expands highlights; γ=1 is identity. Gamma correction compensates nonlinear display/camera response.
- Histogram equalization applies the cumulative distribution: s=T(r)=(L−1)∫p_r(w)dw≈(L−1)Σ p(r_j). The output histogram is approximately uniform. It is automatic, global, parameter-free, and stretches dense gray ranges to improve overall contrast.
- Limitations: noise can be amplified, some regions over-enhanced, discrete levels cannot be perfectly uniform and may merge; for local or nonuniform illumination and specific objects, adaptive/local equalization or histogram specification can be better.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
