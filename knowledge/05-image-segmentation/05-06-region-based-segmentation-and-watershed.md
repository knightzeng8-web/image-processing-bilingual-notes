# 05-06 · 区域分割与分水岭算法 / Region-Based Segmentation and Watershed

[← 第7章 图像分割技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 05 — 第7章 图像分割技术 / Ch.7 · Image Segmentation

**Tags / 标签：** `segmentation` · `region-growing` · `watershed`

## 中文

- 区域生长：在目标内选一个或多个种子点，按相似性准则（灰度差、纹理、颜色距离等）把满足条件的邻域像素不断并入区域，直到没有像素满足为止。关键：种子点选取、生长准则/停止条件；对噪声敏感，可能欠分割或过分割。
- 区域分裂与合并：把图像不断四等分，直到每个子块内的灰度一致（不满足均匀性就分裂）；再合并相邻且满足相似性准则的子块。无需选种子点，但计算量大、边界可能不自然。
- 分水岭：把梯度图像看成地形高度，灰度低处是盆地，水从极小值上升；不同盆地水将汇合处建“坝”，坝即分界线。梯度图在物体边界处高、内部平坦处低，因此分水岭线沿边界；直接使用易过分割。
- 改进：先做平滑/滤波或形态学开闭降噪；用标记（marker）指定内部前景标记和背景标记；在梯度图上做标记分水岭（把非标记极小值抑制），可以得到较干净、黏连目标也能分开的分割。常见流程：距离变换 → 找前景标记 → 强制最小 → 分水岭。

## English

- Region growing: start from one or more seeds inside objects and repeatedly attach neighboring pixels satisfying a similarity criterion (intensity difference, color, texture) until no more pixels qualify. Key choices: seeds and stopping rule. Noise can cause under- or over-segmentation.
- Split-and-merge: recursively split the image into quadrants while a region is not homogeneous; then merge adjacent regions satisfying a similarity predicate. No seeds are needed, but computation is higher and boundaries may be blocky.
- Watershed: view a gradient image as terrain; low-gradient areas are catchment basins. Water rises from local minima; where basins meet, a dam is built—the watershed line. Since gradients are high at object boundaries and low inside, watershed lines tend to follow object boundaries. Direct use easily over-segments from noise.
- Improvements: smooth/denoise first; use markers for foreground and background; marker-controlled watershed suppresses non-marker minima. Typical pipeline: distance transform → foreground markers → impose minima → watershed. Markers prevent over-segmentation and separate touching objects.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
