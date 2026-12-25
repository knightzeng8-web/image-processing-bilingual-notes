# 02-03 · 视野、工作距离、景深与分辨率校核 / Field of View, Working Distance, Depth of Field, and Resolution Checks

[← 第2章 图像采集系统](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 02 — 第2章 图像采集系统 / Ch.2 · Image Acquisition Systems

**Tags / 标签：** `optics` · `fov` · `depth-of-field` · `calculation`

> **Formula / 公式：** `FOV_w = sensor_w / m;  FOV_h = sensor_h / m;  pixel size (object side) = FOV / pixel count`

## 中文

- 视野 FOV 是相机一次成像能覆盖的物方范围：FOV_w = 靶面宽/m，FOV_h = 靶面高/m。工作距离 WD 一般指镜头前端到物体的距离，薄透镜模型里用 u ≈ WD（若忽略镜头主面位置）。
- 选镜头时必须保证横、纵视野都覆盖物体并留余量，即 m ≤ min(靶面宽/物宽, 靶面高/物高)。选定标准焦距后要反查实际 m、FOV 和像素分辨率，不能只算一个方向。
- 物方像素分辨率 = 该方向视野 ÷ 该方向像素数。要求能分辨的最小细节至少占一定像素数时，据此先算所需像素数，再选相机和镜头。
- 景深是物方仍能清晰成像的深度范围。通常：光圈越小（F 数越大）、焦距越短、拍摄距离越远，景深越大；反之越小。景深还应与工作距离、镜头接口、成像圈一起校核。

## English

- Field of view (FOV) is the object-space area imaged by the camera at once: FOV_w = sensor width / m and FOV_h = sensor height / m. Working distance (WD) is roughly the lens front to object distance; the thin-lens model uses u ≈ WD when principal-plane offsets are neglected.
- The lens must cover the object in both directions with margin: m ≤ min(sensor width / object width, sensor height / object height). After choosing a standard focal length, back-calculate the real m, FOV, and object-space pixel spacing; do not check only one axis.
- Object-space pixel size in a direction = FOV in that direction / number of pixels in that direction. If the smallest resolvable detail must cover a certain number of pixels, first estimate the required pixel count, then select camera and lens.
- Depth of field is the object-space depth range that stays acceptably sharp. Generally a smaller aperture (larger f-number), shorter focal length, or greater shooting distance increases depth of field, and the reverse decreases it. Check depth of field together with working distance, mount, and image-circle coverage.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
