# 05-03 · 四种边缘算子：Roberts、Prewitt、Sobel、Laplacian / Four Edge Operators: Roberts, Prewitt, Sobel, and Laplacian

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `edge` · `operator` · `calculation` · `formula`

> **Formula / 公式：** `Sobel Gx=[−1 0 1;−2 0 2;−1 0 1], Gy=[−1 −2 −1;0 0 0;1 2 1]; Laplacian H=[0 1 0;1 −4 1;0 1 0]`

## 中文

- Roberts 算子：用 2×2 对角差分近似梯度。模板 G1=[[1,0],[0,−1]]，G2=[[0,1],[−1,0]]；响应 = |G1|+|G2| 或平方和开方。优点是模板小、计算快、定位较准；缺点是没有邻域平滑、对噪声敏感。
- Prewitt 算子：3×3 等权平滑差分。Gx=[[−1,0,1],[−1,0,1],[−1,0,1]]，Gy=[[−1,−1,−1],[0,0,0],[1,1,1]]。对水平/垂直方向敏感，有平均作用、比 Roberts 抗噪；对对角边缘响应较弱。
- Sobel 算子：把 Prewitt 的中间行/列权重改为 2：Gx=[[−1,0,1],[−2,0,2],[−1,0,1]]，Gy=[[−1,−2,−1],[0,0,0],[1,2,1]]。中心权重更大，平滑与差分兼顾，抗噪性和方向性比 Prewitt 好，是常用的梯度算子。
- Laplacian 算子：二阶微分，四邻域模板 [[0,1,0],[1,−4,1],[0,1,0]]（或正中心+4版本）。无方向性、各向同性，对细线和孤立点敏感，定位准；但无方向信息、对噪声很敏感，通常先高斯平滑（LoG）并检测零交叉。
- 手算：模板通常不翻转（直接加权求和），输出像素取模板中心；只计算模板完整落在图内的内部像素；幅值取绝对值或平方和开方，符号只代表方向。

## English

- Roberts operator uses 2×2 diagonal differences: G1=[[1,0],[0,−1]], G2=[[0,1],[−1,0]]; response is |G1|+|G2| or Euclidean norm. It is small, fast, and localizes well, but has no neighborhood smoothing and is noise-sensitive.
- Prewitt operator uses 3×3 equal-weight smoothing-differencing: Gx=[[−1,0,1],[−1,0,1],[−1,0,1]], Gy=[[−1,−1,−1],[0,0,0],[1,1,1]]. It responds to horizontal/vertical edges, averages noise somewhat (better than Roberts), but responds less to diagonal edges.
- Sobel operator changes Prewitt's middle row/column weights to 2: Gx=[[−1,0,1],[−2,0,2],[−1,0,1]], Gy=[[−1,−2,−1],[0,0,0],[1,2,1]]. The stronger center weight balances smoothing and differencing, giving better noise robustness and directionality than Prewitt.
- Laplacian is second-order: four-neighbor template [[0,1,0],[1,−4,1],[0,1,0]] (or its positive-center version). It is isotropic, sensitive to fine lines and isolated points, localizes well, but gives no direction and is very noise-sensitive. Usually smooth with a Gaussian first (LoG) and detect zero crossings.
- Hand calculation: apply the mask by weighted summation at each interior pixel where it fits; magnitude uses absolute value or square root of sum of squares; sign only indicates direction.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
