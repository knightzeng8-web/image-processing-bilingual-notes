# 09-01 · 变形模型的基本思想、核心特点与关键问题 / Deformable Models: Basic Idea, Core Features, and Key Problems

[← 补充② 变形模型技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 09 — 补充② 变形模型技术 / Supplement · Deformable Models

**Tags / 标签：** `deformable` · `snake` · `overview`

## 中文

- 变形模型（Deformable Model）：一种基于能量最小化原理、能根据图像数据自适应形变的参数曲线、曲面或实体。形象理解为一根有弹性的橡皮筋或有张力的薄膜，在图像力作用下贴合目标边界。
- 四个核心特点：①多学科融合——几何学（拓扑/形状表示）、物理学（弹性形变）和近似理论结合；②内外力博弈——外部图像力把曲线拉向真实边缘，内部平滑约束防止过度拉伸和打结；③迭代演化——不断迭代优化使能量减小，总能量最小时曲线停在目标边界；④强交互性——可人工给初始轮廓或修正，帮助跳出错误局部极小。
- 两个绕不开的关键问题：①确定适当的初始轮廓位置（太远易收敛错边）；②选择合适的能量函数，即设计模型受什么样的“引力”（边缘、区域灰度、先验形状等）。
- 典型应用：医学图像中提取心脏、血管、脑皮层等边界或中心线；视频序列中用上一帧结果初始化下一帧跟踪非刚性运动。

## English

- A deformable model is a parametric curve, surface, or solid that adapts to image data by minimizing an energy. Intuitively it is an elastic rubber band or a stretched membrane pulled toward object boundaries by image forces.
- Four core features: (1) multidisciplinary—geometry for shape/topology, physics for elastic deformation, approximation theory; (2) balance of internal and external forces—image forces attract the curve to real edges while smoothness prevents overstretch and self-crossing; (3) iterative evolution—energy is reduced until the minimum coincides with the boundary; (4) interactivity—a user can provide or correct the initial contour to escape local minima.
- Two unavoidable problems: (1) choose a suitable initial contour position (too far may converge to a wrong edge); (2) design an energy function, i.e., what “forces” attract the model—edges, region intensity, shape priors, etc.
- Typical uses: extracting boundaries or centerlines of heart, vessels, and cortex in medical images; tracking nonrigid motion in video by initializing each frame from the previous result.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
