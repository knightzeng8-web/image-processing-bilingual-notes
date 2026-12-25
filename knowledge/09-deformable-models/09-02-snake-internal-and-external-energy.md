# 09-02 · Snake 主动轮廓模型：内部能量与外部能量 / Snake Active Contour: Internal and External Energy

[← 补充② 变形模型技术](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 09 — 补充② 变形模型技术 / Supplement · Deformable Models

**Tags / 标签：** `deformable` · `snake` · `formula` · `energy`

> **Formula / 公式：** `E = ∫[E_int(c(s)) + E_ext(c(s))] ds;  E_int = ½[α|c′|² + β|c″|²];  E_ext = E_image + E_con`

## 中文

- Snake（主动轮廓模型）：用参数曲线 c(s)=(x(s),y(s)) 表示轮廓，在图像平面中像蛇一样滑动变形，使能量泛函 E=∫₀¹[E_int(c(s))+E_ext(c(s))]ds 最小。
- 内部能量 E_int = ½[α|c′(s)|² + β|c″(s)|²]：一阶导数项（α 弹性/张力）不希望曲线被拉长，倾向收缩并保持连续；二阶导数项（β 刚性/弯曲度）不希望曲线弯曲过度、防止打结，使曲线平滑。α、β 是权重。
- 外部能量 E_ext = E_image + E_con。E_image 由图像决定：提边缘常用负梯度平方或 −γ|∇I(x,y)|，因为边缘梯度大处能量低，像磁铁把曲线拉向边缘；E_con 是人为约束/先验（如指定点、引导曲线）。
- 提取血管中心线而不是边缘时，外部能量必须加灰度项，如 E_ext = λ·I(x,y) + γ|∇I(x,y)|（符号按目标明暗）：因为血管内造影剂高亮，灰度项把曲线引到管腔灰度极值（中心），单靠梯度只能停在边缘。
- Snake 局限：对初始轮廓敏感、易陷入局部极小；单条曲线不能处理拓扑变化（血管分叉/新孔洞）；α/β 太大或太小会过平滑或打结；对噪声、弱边缘需调整权重或先平滑。

## English

- A Snake is an active parametric contour c(s)=(x(s),y(s)) that slides and bends in the image plane to minimize the energy functional E=∫₀¹[E_int(c(s))+E_ext(c(s))]ds.
- Internal energy E_int=½[α|c′(s)|²+β|c″(s)|²]. The first-derivative term α is elasticity/tension: it resists stretching and encourages shrinkage/continuity. The second-derivative term β is rigidity/bending: it resists sharp curvature, prevents kinking, and keeps the curve smooth. α and β are weights.
- External energy E_ext=E_image+E_con. E_image comes from the image: for edges, use negative gradient magnitude or −γ|∇I(x,y)|, so energy is low at strong edges and attracts the snake. E_con embeds user constraints or priors such as guide points.
- To extract a vessel centerline rather than edges, add an intensity term: e.g. E_ext=λ·I(x,y)+γ|∇I(x,y)| with signs depending on polarity. Contrast agent makes the vessel bright, so the intensity term pulls the contour to the lumen center (intensity extremum), while gradient alone stops at borders.
- Limits: sensitivity to initialization and local minima; a single contour cannot change topology (vascular branching or new holes); α/β imbalance causes oversmoothing or knotting; weak edges/noise require weight tuning or prior smoothing.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
