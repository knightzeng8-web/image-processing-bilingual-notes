# 02-02 · 薄透镜成像公式与放大率 / Thin-Lens Equation and Magnification

[← 第2章 图像采集系统](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 02 — 第2章 图像采集系统 / Ch.2 · Image Acquisition Systems

**Tags / 标签：** `optics` · `formula` · `calculation`

> **Formula / 公式：** `1/f = 1/u + 1/v;  m = v/u = h'/h;  m = f/(u − f);  f = m·u/(1 + m)`

## 中文

- 薄透镜成像公式：1/f = 1/u + 1/v。f 为焦距，u 为物距（物体到镜头光心距离），v 为像距（镜头到清晰像/传感器距离）。
- 横向放大率定义为像高与物高之比，也等于像距与物距之比：m = v/u = h′/h。工业成像中被测物通常较远，u 可近似为工作距离。
- 联立得常用工程式：f = m·u/(1 + m)，以及已知 f 和 u 时的 m = f/(u − f)（u > f 成实像）。
- 物距固定时，增大焦距 f 会使放大率 m 增大、同一靶面下视野变小；增大物距 u 则 m 减小、视野变大。

## English

- Thin-lens equation: 1/f = 1/u + 1/v, where f is the focal length, u the object distance (object to lens), and v the image distance (lens to a sharply focused image or sensor).
- Transverse magnification is the ratio of image height to object height and also equals image distance over object distance: m = v/u = h′/h. In machine vision the object is usually far enough that u can be approximated by the working distance.
- Eliminating v gives the practical design forms f = m·u/(1 + m), and for given f and u: m = f/(u − f) for a real image with u > f.
- For fixed object distance, a longer focal length increases m and reduces the field of view on the same sensor. Increasing u reduces m and widens the field of view.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
