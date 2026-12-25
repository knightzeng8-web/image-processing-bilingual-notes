# 08-01 · 运动分析的三大方法：光流法、匹配法、变形模型 / Three Motion-Analysis Frameworks: Optical Flow, Matching, and Deformable Models

[← 补充① 运动图像序列分析](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 08 — 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

**Tags / 标签：** `motion` · `overview` · `optical-flow` · `matching` · `deformable`

## 中文

- 光流法：分析连续帧中像素表观亮度模式的运动，估计每个像素的瞬时速度矢量，得到稠密光流场；适合纹理丰富、帧间位移小、光照稳定、连续非刚性形变。
- 匹配法：在前后帧提取特征/骨架点并找对应关系，由位置差得到运动向量，输出稀疏运动场；适合纹理稀疏或帧间位移大的场景，计算量较小、对整体亮度变化较稳。
- 变形模型：用能量最小化驱动参数曲线/曲面自适应形变（如 Snake），输出模型参数随时间的演化；适合心脏、血管等非刚性物体轮廓跟踪，可结合时序继承。
- 光流场不是二维运动场：光流是表观亮度运动，还受光照和纹理影响；均匀自转球体、理发店旋转灯柱、光照变化都可出现光流≠真实运动的反例。

## English

- Optical flow estimates apparent motion of intensity patterns between consecutive frames as a dense velocity vector per pixel. It suits texture-rich scenes with small inter-frame displacement, stable illumination, and continuous nonrigid deformation.
- Matching finds correspondences between features or skeleton points in consecutive frames and uses their position difference as motion vectors. Its output is sparse; it handles sparse texture or larger displacement with lower computation and more robustness to global brightness changes.
- Deformable models evolve parametric curves/surfaces (e.g., Snake) by energy minimization; the output is model-parameter evolution over time. They suit nonrigid contours such as the heart or vessels and can exploit temporal inheritance.
- Optical flow is not identical to the true 2-D motion field: it is apparent intensity motion affected by illumination and texture. A rotating uniform sphere, a revolving barber pole, or changing lighting can give flow that differs from true motion.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
