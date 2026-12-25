# 08-04 · 基于匹配的运动分析：约束、代价函数与动态规划 / Matching-Based Motion Analysis: Constraints, Cost Function, and Dynamic Programming

[← 补充① 运动图像序列分析](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 08 — 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

**Tags / 标签：** `motion` · `matching` · `constraints` · `dynamic-programming`

> **Formula / 公式：** `Cost = |Δd| + λ·|κ₂−κ₁| + η·|n−n_p|;  DP complexity O(MN)`

## 中文

- 核心思想：先把每帧中的特征点、骨架或轮廓点提取出来，再在前一帧与当前帧的点集之间找可靠对应，位置差即运动向量；结果稀疏但可处理大位移和纹理稀疏的造影/心脏场景。
- 三大物理约束：①存在性约束——可见点在另一帧一般应有对应（也允许漏检，不强制全匹配）；②单调性约束——沿有序曲线的对应顺序不能交叉颠倒；③位移约束——限制搜索范围/最大位移，避免把相距很远的点强行配错。
- 代价函数通常三项：|Δd| 运动向量/局部形变平滑项，λ|κ₂−κ₁| 局部曲率相似项（保持形状），η|n−n_p| 顺序/未匹配惩罚项（越界约束）；λ、η 是权重。循环边界使首尾相邻。
- 动态规划（DP）：把两帧点集排成 M×N 网格，三种转移：匹配当前点对（对角，累加代价）、跳过第一帧一个点（水平）、跳过第二帧一个点（竖直）；求起点到终点的最小代价路径并回溯得到对应，复杂度 O(MN)。优点：全局最优、能处理遮挡/漏检；缺点：依赖特征质量（骨架断裂/分叉/噪声一步错步步错）。同心圆实验合适，偏心大位移时固定权重会局部畸变，需自适应权重或分层匹配。

## English

- Idea: extract feature, skeleton, or contour points in each frame, then establish reliable correspondences between the previous and current point sets; the position difference is the motion vector. The field is sparse but can handle large displacement and texture-sparse angiograms or heart motion.
- Three physical constraints: (1) existence—a visible point generally has a counterpart in the other frame, though misses are allowed; (2) monotonicity—correspondences along an ordered curve cannot cross or reverse order; (3) displacement—limit search range/maximum displacement to reject implausible matches.
- Typical three-term cost: |Δd| penalizes non-smooth motion/deformation; λ|κ₂−κ₁| penalizes curvature differences to preserve local shape; η|n−n_p| is an order/unmatched penalty; λ,η weight the terms. With cyclic boundaries, the last and first points are neighbors.
- Dynamic programming: arrange the two point sets as an M×N grid with three moves—match a pair (diagonal, add match cost), skip a point of the first frame (horizontal), skip a point of the second (vertical). Find and trace the minimum-cost path; complexity O(MN). Strength: global optimum and handles occlusion/missed points. Weakness: depends on feature quality—broken or false skeleton points propagate errors. Concentric-circle deformation works; eccentric large displacements can distort under fixed weights, needing adaptive weights or hierarchical matching.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
