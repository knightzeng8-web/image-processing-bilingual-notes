# 09-04 · 三维变形曲面：超二次曲面 SQ、扩展 ESQ 与能量 EOF / 3-D Deformable Surfaces: Superquadrics (SQ), Extended SQ, and EOF

[← 补充② 变形模型技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 09 — 补充② 变形模型技术 / Supplement · Deformable Models

**Tags / 标签：** `deformable` · `sq` · `esq` · `eof` · `3d`

> **Formula / 公式：** `SQ has 5 shape parameters: αx, αy, αz, ε1, ε2;  fitting error EOF = Σ[F(x_i,y_i,z_i) − 1]²`

## 中文

- 超二次曲面 SQ（Superquadric）：用少量参数描述三维闭合形状。基本参数共 5 个：三个尺度 αx,αy,αz 和两个形状参数 ε1,ε2（形状指数）。隐式方程 F(x,y,z)=1（基于幂函数/绝对值），参数可变即“变形”。
- 形状指数影响外形：ε=1 为椭球/球；ε→0 趋向方块；ε=0.5 为圆角过渡；ε 取 2、4 等形成八面体/星形等更尖锐或内凹的形状（具体对应看两个 ε 的组合）。
- 扩展超二次曲面 ESQ：把常量 ε1、ε2 换成随空间角度变化的函数（如含 arctan 的角度函数），打破 SQ 的固有对称性，从而能拟合心脏、脑皮层等不对称/局部变形的生物器官。
- EOF（Energy of Fit）= Σ_i [F(x_i,y_i,z_i)−1]²：在目标表面取 N 个点，隐式方程 F=1 时误差为 0，优化形状参数使 EOF 最小即得到对目标的拟合。MRI 脑皮层可从粗到细扩张贴合沟回；心脏 CT/MR 序列可把上一帧曲面作为下一帧初值，逐帧继承跟踪收缩/舒张并量化体积、射血分数。局限：SQ/ESQ 是全局低维参数化模型，难以表示非常锐利的局部凹陷或分叉。

## English

- A superquadric (SQ) describes a closed 3-D shape with few parameters: three scales αx, αy, αz and two shape exponents ε1, ε2 (five total). Its implicit equation F(x,y,z)=1 uses powers/absolute values; changing parameters changes the shape.
- Shape exponents control form: ε=1 gives an ellipsoid/sphere; ε→0 approaches a box; ε=0.5 gives rounded transitions; values 2 or 4 give octahedral or star-like sharper or pinched shapes depending on the ε pair.
- Extended superquadrics (ESQ) replace constant ε1, ε2 by functions of spatial angle (with arctan terms), breaking the intrinsic symmetry of SQ to fit asymmetric or locally deformed organs such as the brain cortex or heart.
- EOF (Energy of Fit) = Σ_i[F(x_i,y_i,z_i)−1]². Sample N points on the target surface; F=1 is zero error, so minimizing EOF over shape parameters fits the surface. MRI cortex can be recovered by coarse-to-fine expansion into sulci; cardiac CT/MR sequences can use the previous surface as the next initial shape (temporal inheritance) to track contraction/relaxation and quantify volume or ejection fraction. Limitation: SQ/ESQ are global low-dimensional models and may fail to represent very sharp local concavities or branching.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
