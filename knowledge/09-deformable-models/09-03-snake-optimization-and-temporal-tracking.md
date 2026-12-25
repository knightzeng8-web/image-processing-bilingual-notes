# 09-03 · Snake 的三种求解方法与视频追踪三步走 / Solving Snake: Three Optimization Methods and Three-Step Temporal Tracking

[← 补充② 变形模型技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 09 — 补充② 变形模型技术 / Supplement · Deformable Models

**Tags / 标签：** `deformable` · `snake` · `optimization` · `tracking`

> **Formula / 公式：** `Variational Euler–Lagrange: α·c″ − β·c″″ − ∇E_ext = 0;  greedy local update over a small neighborhood`

## 中文

- 变分法：把能量泛函的极值转化为 Euler–Lagrange 偏微分方程（常见形式 αc″−βc″″−∇E_ext=0），离散后用迭代/有限差分求解。理论严谨，但计算复杂、易陷局部极小，对初值/数值稳定性要求高。
- 动态规划法：把轮廓离散为控制点，每个点在搜索窗内取候选位置，把弹性/刚性/外部能量转成局部代价，递推累计最小代价并回代。可保证全局最优，但运算量和存储随状态数、控制点数增长大。
- 贪婪算法：从当前点开始，在当前点的局部邻域（如3×3）中逐点寻优，使总能量下降；实现极简单、速度快、无需大量存储，虽不保证全局最优，但配合“时序继承”的接近初值效果好，工程常用。
- 视频追踪三步走：①初始设定——第一帧手动或自动给初始轮廓，不必很精确；②时序继承——把前一帧收敛后的 Snake 位置作为当前帧的初始轮廓（核心）；③局部迭代收敛——施加当前帧图像力，短时间迭代使曲线贴合新边界。因为相邻帧运动小，初值已很近，收敛快且不易陷局部极小。

## English

- Calculus of variations converts stationary energy into an Euler–Lagrange PDE (commonly αc″−βc″″−∇E_ext=0), solved by finite differences/iteration. It is rigorous but computationally complex and prone to local minima.
- Dynamic programming discretizes the contour into control points; each point chooses candidates within a search window. Elastic, rigidity, and external energies become local costs, and cumulative minimum cost is propagated and backtracked. It can find the global optimum but memory/time grow with states and control points.
- Greedy algorithms move each point in a small local neighborhood (e.g., 3×3) to lower total energy. Extremely simple, fast, and low-memory; not globally optimal, but effective when initialized near the target—which temporal inheritance provides—so it is widely used in practice.
- Three-step video tracking: (1) Initialize a manual or automatic contour in the first frame—need not be precise. (2) Temporal inheritance—use the previous frame's converged Snake as the current frame's initial contour (the key). (3) Local iterative convergence—apply current-frame image forces and iterate briefly so the curve snaps to the new boundary. Small inter-frame motion makes the initialization close, giving fast convergence and reducing local-minimum traps.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
