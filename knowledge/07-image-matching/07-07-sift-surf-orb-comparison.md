# 07-07 · SIFT、SURF 与 ORB 三种局部特征对比 / Comparing SIFT, SURF, and ORB Local Features

[← 第9章 图像匹配](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 07 — 第9章 图像匹配 / Ch.9 · Image Matching

**Tags / 标签：** `matching` · `sift` · `surf` · `orb` · `comparison`

## 中文

- SIFT：128 维浮点梯度直方图描述子；尺度/旋转不变性较好、精度高；计算和存储开销最大，适合离线、精度优先的配准。
- SURF：用积分图和平方滤波框近似 Hessian 检测尺度空间，用 Haar 小波响应构成 64（或 128）维浮点描述子；较快，精度与速度折中，但抗尺度/旋转仍较好。
- ORB：金字塔 FAST 角点 + 灰度质心方向 + rBRIEF 二进制描述子；用 Hamming 距离匹配，最快、最省存储，但尺度与视角稳定性有限，适合实时/嵌入式。
- 对比维度可从：描述子维数与形式、匹配距离、尺度/旋转鲁棒性、速度/内存、适用场景来答。

## English

- SIFT: 128-D floating-point gradient-histogram descriptor; strong scale/rotation robustness and high accuracy; highest computation and storage cost, suited to offline accuracy-first registration.
- SURF: uses integral images and box filters to approximate Hessian scales, and Haar-wavelet responses to form a 64(–128)-D floating descriptor; faster, a compromise between speed and accuracy with good robustness.
- ORB: FAST corners over a pyramid, intensity-centroid orientation, rBRIEF binary descriptor, Hamming-distance matching. Fastest and most compact, with limited scale/viewpoint stability; suitable for real-time and embedded use.
- Compare along: descriptor dimensionality/type, matching metric, scale/rotation robustness, speed/memory, and typical applications.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
