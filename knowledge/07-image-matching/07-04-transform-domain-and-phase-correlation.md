# 07-04 · 变换域模板匹配与相位相关 / Transform-Domain Template Matching and Phase Correlation

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `fft` · `phase-correlation`

> **Formula / 公式：** `Cross-correlation via FFT: IFFT( F(S)·conj(F(T)) );  Phase correlation: IFFT( (F_S·conj(F_T))/|F_S·conj(F_T)| )`

## 中文

- 变换域匹配：把图像/模板变换到另一表示域，在变换域度量相似性或利用变换性质估计位移。频域中，空间域的卷积/互相关对应频域相乘，从而可用 FFT 快速计算所有平移位置的匹配。
- FFT 互相关步骤：把搜索图和模板补零到相同尺寸（避免周期卷积回绕）→ 分别做 FFT → 搜索图频谱乘模板频谱的复共轭 → IFFT 得互相关图 → 在有效平移范围内找峰值，峰值位置对应模板位置（需注意坐标翻转/循环移位）。
- 相位相关：对互相关谱取相位，即除以模长（或加小量避免零除）得归一化交叉功率谱，再做 IFFT；理想整体平移时相关峰很尖锐，能估计平移且对光照亮度变化较稳健。峰值需做亚像素插值（如抛物线拟合）。
- 适用与局限：FFT/相位相关擅长两幅同尺寸图像的整体平移配准；旋转、尺度变化需先转换到对数极坐标或借助特征匹配。边界、填充、频谱泄漏会影响峰值；整幅图无重叠或非平移变换时不可靠。

## English

- Transform-domain matching maps images or templates into another domain to measure similarity or exploit transform properties. In frequency domain, convolution/cross-correlation becomes multiplication, so FFT computes match scores for all shifts efficiently.
- FFT cross-correlation steps: zero-pad the search image and template to a common size (avoid circular wraparound) → FFT each → multiply the search spectrum by the complex conjugate of the template spectrum → inverse FFT to obtain the correlation map → find the peak in valid shift range and map to template position (mind coordinate reversal/wraparound).
- Phase correlation: normalize the cross-power spectrum by its magnitude (add a small epsilon for zero division), then inverse FFT. For a pure translation the correlation peak is very sharp; it estimates global shift robustly under brightness changes. Subpixel accuracy comes from peak interpolation such as a parabola.
- Scope and limits: FFT/phase correlation is best for global translation of same-size images. Rotation or scale requires log-polar mapping or feature-based matching. Borders, padding, and spectral leakage affect the peak; non-overlapping or non-translation scenes are unreliable.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
