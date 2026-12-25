# 08-02 · 光流法的核心假设与光流约束方程 / Optical Flow: Core Assumptions and Constraint Equation

[← 补充① 运动图像序列分析](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 08 — 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

**Tags / 标签：** `motion` · `optical-flow` · `formula` · `derivation`

> **Formula / 公式：** `Brightness constancy + small motion ⇒ I_x·u + I_y·v + I_t = 0, with u=dx/dt, v=dy/dt`

## 中文

- 光流定义：通过分析连续图像帧中像素表观亮度模式的表观运动，估计像素瞬时速度矢量形成光流场，进而推断目标运动信息。
- 两个核心假设：①亮度恒定——同一物理点在不同帧的灰度不变；②小运动——相邻帧间位移足够小，可以用一阶泰勒展开近似。
- 推导：I(x,y,t)=I(x+dx,y+dy,t+dt)；一阶展开并利用亮度恒定得到 I_x·dx + I_y·dy + I_t·dt = 0，两边除以 dt 得光流约束方程 I_x u + I_y v + I_t = 0，其中 u=dx/dt、v=dy/dt。
- 该方程每个像素只有一个约束，却有两个未知速度分量（u,v），因此是欠定的；需引入全局或局部附加约束才能求解。

## English

- Optical flow estimates the apparent motion of intensity patterns across frames as an instantaneous velocity vector per pixel, forming a dense field from which object motion can be inferred.
- Two key assumptions: (1) brightness constancy—the same physical point keeps its gray value between frames; (2) small motion—frame-to-frame displacement is small enough for a first-order Taylor approximation.
- Derivation: I(x,y,t)=I(x+dx,y+dy,t+dt). First-order expansion plus brightness constancy gives I_x·dx + I_y·dy + I_t·dt = 0; divide by dt: I_x u + I_y v + I_t = 0, where u=dx/dt and v=dy/dt.
- This is one equation per pixel with two unknown velocity components (u,v); it is underdetermined and needs additional global or local constraints.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
