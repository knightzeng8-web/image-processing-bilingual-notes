# 08-03 · 孔径问题、Horn–Schunck 全局平滑与 Lucas–Kanade 局部约束 / Aperture Problem, Horn–Schunck Global Smoothness, and Lucas–Kanade Local Least Squares

[← 补充① 运动图像序列分析](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 08 — 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

**Tags / 标签：** `motion` · `optical-flow` · `aperture-problem` · `hs` · `lk` · `formula`

> **Formula / 公式：** `Only normal component visible: V⊥ = −I_t / √(I_x²+I_y²);  LK: [u v]ᵀ = (Aᵀ A)⁻¹ Aᵀ b`

## 中文

- 孔径问题：局部窗口只看到一小段直边时，沿边缘方向的运动与切向速度不能区分，只能求出沿梯度（法向）的速度分量 V⊥ = −I_t / √(I_x²+I_y²)；这就是光流方程欠定的几何本质。
- Horn–Schunck（全局平滑）：假设相邻像素运动相似，构造全局能量 E=∬[(I_x u+I_y v+I_t)² + α²(|∇u|²+|∇v|²)] dxdy，用变分法/迭代求使数据项与平滑项折中的稠密光流。α 越大越平滑，但边界处可能过平滑。
- Lucas–Kanade（局部平滑）：假设一个小窗口内 u、v 常数，对窗口内每个像素写光流方程得超定方程组 A·[u,v]ᵀ = b；最小二乘解 (AᵀA)⁻¹Aᵀb，其中 AᵀA 是结构张量。
- LK 可解条件：AᵀA 的两个特征值都大（角点/纹理丰富区）；一条边只有一个特征值大→孔径问题，平坦区两特征值都小→无解。大位移时线性近似失效，可用图像金字塔由粗到精或特征匹配。光流局限：对噪声/光照极敏感、大位移易失效、纯色无纹理区域无法计算。

## English

- Aperture problem: through a small window showing only a straight edge, motion along the edge is confusable with tangential velocity; only the normal-to-gradient component is observable: V⊥=−I_t/√(I_x²+I_y²). This is the geometric reason the flow equation is underdetermined.
- Horn–Schunck (global smoothness): assume neighboring pixels move similarly and minimize E=∬[(I_x u+I_y v+I_t)² + α²(|∇u|²+|∇v|²)] dxdy by variational/iterative optimization to obtain dense flow. Larger α gives smoother flow but may oversmooth edges.
- Lucas–Kanade (local smoothness): assume u,v are constant in a small window; each pixel gives an equation, forming an overdetermined linear system A·[u,v]ᵀ=b. The least-squares solution is [u,v]ᵀ=(AᵀA)⁻¹Aᵀb, with AᵀA a structure tensor.
- LK is reliable when both eigenvalues of AᵀA are large (textured corner). On an edge only one eigenvalue is large—aperture ambiguity; in flat regions both are small—no solution. For large displacement, use a coarse-to-fine image pyramid or feature matching. Optical-flow limits: noise/illumination sensitivity, failure at large displacement, and no motion information in textureless regions.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
