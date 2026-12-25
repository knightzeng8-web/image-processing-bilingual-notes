# 07-06 · ORB 算法：检测、描述、匹配全流程 / ORB: Complete Detection, Description, and Matching Pipeline

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `orb` · `workflow` · `fast`

> **Formula / 公式：** `oFAST + rBRIEF → Hamming distance → RANSAC homography; θ = atan2(m01, m10)`

## 中文

- ORB（Oriented FAST and Rotated BRIEF）＝ oFAST 关键点检测 + rBRIEF 二进制描述子，速度比 SIFT/SURF 快、存储小，适合实时场景。答题按流程写：
- ① oFAST 检测：在图像金字塔各层用 FAST 检测角点（圆形邻域内足够多灰度差超阈值的点）；按 Harris 响应/非极大值抑制保留稳定角点，并计算中心到灰度质心的方向 θ=atan2(m01,m10)，使特征具有旋转方向。
- ② rBRIEF 描述：在旋转对齐后的邻域内选若干像素点对，比较两点灰度大小生成 0/1 串；通过贪心选出低相关、高区分力的采样点对（rBRIEF），得到二进制描述子。
- ③ 匹配：两个二进制描述子用 Hamming 距离（异或后数1的个数）比较，取最近邻（常设比值/阈值）作为初匹配；汉明距离小也可能误配。
- ④ 几何验证：用 RANSAC 随机采样多对点估计单应矩阵 H，保留满足几何一致性的内点、剔除外点（局部外观相似但位置不满足同一变换的误配）；最后用 H 经 imwarp 配准/拼接。特点：速度快、二进制省内存、对旋转稳健，尺度适应性有限（依赖金字塔），大幅视角/模糊下不如 SIFT 稳定。

## English

- ORB (Oriented FAST and Rotated BRIEF) = oFAST keypoint detector + rBRIEF binary descriptor. It is faster and more compact than SIFT/SURF for real-time use. Present it as a pipeline:
- 1) oFAST detection: run FAST at layers of an image pyramid (corner where enough pixels in a circular neighborhood differ in intensity beyond a threshold). Retain stable corners by Harris response/non-maximum suppression, and compute orientation from intensity centroid to the center: θ=atan2(m01,m10).
- 2) rBRIEF description: on the rotation-aligned patch, compare selected pixel pairs and write a 0/1 bit per pair. Greedy selection of low-correlation, high-variance pairs gives rBRIEF binary descriptors.
- 3) Matching: compare binary descriptors by Hamming distance = number of differing bits after XOR; nearest neighbor with ratio/threshold. A small Hamming distance alone can still be a false match.
- 4) Geometric verification: RANSAC randomly samples point pairs, estimates homography H, keeps geometrically consistent inliers, rejects outliers whose local appearance looked similar. Warp/stitch with H. ORB is fast and memory-light with rotation robustness; scale robustness is limited (depends on pyramid), and it is less stable than SIFT for large viewpoint/blur changes.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
