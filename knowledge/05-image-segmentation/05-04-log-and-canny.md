# 05-04 · LoG 与 Canny 边缘检测 / LoG and Canny Edge Detection

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `edge` · `log` · `canny`

## 中文

- LoG（Laplacian of Gaussian）：先用高斯平滑 σ 抑制噪声，再取拉普拉斯二阶导数，最后检测零交叉点。噪声越强 σ 应越大；平滑越好但定位精度下降。它适合检测细线和斑点中心。
- Canny 的四个步骤：① 高斯平滑；② 用一阶导数（Sobel）求梯度幅值和方向；③ 非极大值抑制（NMS）：沿梯度方向只保留局部最大，细化边缘；④ 双阈值 + 滞后连接：高阈值保强边，低阈值把与强边相连的弱边接入，减小断边和伪边。
- Canny 的三条准则：低错误率（少漏检、少误检）、高定位精度、每个边缘点只响应一次（单响应）。
- 比较：Roberts/Prewitt/Sobel 是一阶梯度；Laplacian 是二阶无方向；LoG 是二阶先平滑；Canny 是基于梯度的多阶段最优综合。考题通常只要求会手算前四种模板，Canny/LoG 按简答准备。

## English

- LoG (Laplacian of Gaussian): smooth with a Gaussian of σ to suppress noise, apply the second-order Laplacian, then locate zero crossings. Larger σ for noisier images; more smoothing improves robustness but reduces localization accuracy. Useful for fine lines and blobs.
- Canny's four steps: (1) Gaussian smoothing; (2) compute gradient magnitude and direction (e.g., Sobel); (3) non-maximum suppression keeps only local maxima along gradient direction to thin edges; (4) double thresholding with hysteresis: strong edges from the high threshold, weak edges kept only if connected to strong ones.
- Canny's three criteria: low error rate (few missed and false edges), accurate localization, and one single response per edge.
- Comparison: Roberts/Prewitt/Sobel are first-order gradient operators; Laplacian is isotropic second-order; LoG smooths before second differentiation; Canny is a multi-stage gradient method. Only the first four templates are hand-calculated here; treat LoG/Canny as short-answer knowledge.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
