# 04-01 · 灰度线性变换与分段线性变换 / Linear and Piecewise-Linear Gray-Level Transformations

[← 第4章 图像预处理技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 04 — 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

**Tags / 标签：** `gray-transform` · `contrast` · `formula`

> **Formula / 公式：** `s = a·r + b;  slope of a segment = (s_b − s_a)/(r_b − r_a)`

## 中文

- 灰度线性变换：s = a·r + b（r 为输入灰度，s 为输出）。|a|>1 时斜率变陡、对比度增大；0<a<1 时对比度减小；a<0 可做亮度反转。b 控制整体明暗，不改变线性段内的对比度。
- 局限：线性变换对所有灰度一视同仁。若直方图集中在较窄区间，可先把该区间拉伸到全范围；超出区间两端会被截断成纯黑或纯白，可能丢失细节。
- 分段线性变换：把灰度轴分成若干区间，每段用独立直线。转折点 (r_k, s_k) 的斜率 k_i=(s_i−s_{i−1})/(r_i−r_{i−1})；提高目标灰度段的斜率即可增强该段对比度，同时压缩其他段。
- 设计原则：折点应落在直方图的谷或关注目标的灰度范围；一般保持各段斜率非负（单调），避免灰度顺序翻转；公式比线性变换灵活，但折点需按任务选取。

## English

- Linear gray transformation: s = a·r + b, with input gray r and output gray s. |a|>1 steepens the mapping and increases contrast; 0<a<1 reduces contrast; a<0 reverses intensities. The offset b changes overall brightness but not contrast inside the unclipped range.
- Limitation: one slope treats all gray levels equally. If the histogram lies in a narrow band, stretch that band to the full range; values beyond the chosen ends clip to black or white and lose detail.
- Piecewise-linear transformation: partition the gray axis into intervals, each with its own line. For breakpoints (r_i, s_i), the slope is k_i=(s_i−s_{i−1})/(r_i−r_{i−1}). Increase the slope for the target gray band to enhance its contrast while compressing other bands.
- Design rules: place breakpoints at histogram valleys or at the gray range of the object of interest; usually keep slopes nonnegative (monotonic) so gray ordering is preserved. This is more flexible than one line but needs task-dependent breakpoints.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
