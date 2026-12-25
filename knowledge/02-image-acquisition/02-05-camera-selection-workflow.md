# 02-05 · 相机与镜头的选型步骤（计算题模板） / Camera-and-Lens Selection Workflow (Calculation Template)

[← 第2章 图像采集系统](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 02 — 第2章 图像采集系统 / Ch.2 · Image Acquisition Systems

**Tags / 标签：** `design` · `calculation` · `camera` · `workflow`

> **Formula / 公式：** `N ≥ FOV / Δ (both axes);  m = f/(u − f);  FOV = sensor/m`

## 中文

- ① 明确需求：被测物尺寸/最小特征尺寸、检测精度、工作距离范围、视场余量、运动速度、颜色与接口要求。
- ② 先算分辨率：若允许物方像素间距为 Δ，则每个方向像素数至少 N_w ≥ 物宽/Δ、N_h ≥ 物高/Δ（或按最小特征占 2~3 像素留余量），据此选相机像素规模。
- ③ 选靶面与镜头：按 m ≤ min(靶面宽/物宽, 靶面高/物高) 控制放大率；由工作距离 u 与所需 m 求 f = m·u/(1+m)，再靠到标准焦距。
- ④ 反查校验：由实际 f 计算 m_实际 = f/(u−f)、实际两方向视野与物方像素间距，检查是否拍全且精度达标；再校核景深、镜头接口/成像圈、光源、帧率与预算。若只够一轴，需换更大靶面/更低放大率/更高分辨率。

## English

- (1) Define requirements: object size and smallest feature, required accuracy, working-distance range, field margin, speed, color, and interface.
- (2) Estimate resolution first: if the allowed object-space pixel spacing is Δ, each axis needs N_w ≥ object width/Δ and N_h ≥ object height/Δ (or allow 2–3 pixels per critical feature). Choose the camera pixel count from this.
- (3) Choose sensor and lens: keep m ≤ min(sensor width/object width, sensor height/object height). With working distance u and required m, compute f = m·u/(1+m), then round to a standard focal length.
- (4) Back-check: using actual f, compute m = f/(u−f), actual FOV in both directions, and object-space pixel spacing. Confirm complete coverage and precision, then check depth of field, mount/image circle, illumination, frame rate, and budget. If one axis fails, use a larger sensor, lower magnification, or more pixels.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
