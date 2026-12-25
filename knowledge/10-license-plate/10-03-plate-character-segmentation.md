# 10-03 · 车牌示例：字符分割、投影与归一化 / Plate Example: Character Segmentation, Projection, and Normalization

[← 补充③ 车牌识别工程示例](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 10 — 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

**Tags / 标签：** `license-plate` · `projection` · `segmentation` · `character`

> **Formula / 公式：** `Row projection: sum binary foreground along rows → find character band; column projection: find zero/nonzero runs → characters`

## 中文

- 裁剪后的车牌灰度图用 Otsu 重新二值化：Otsu 自动找阈值；用行投影（对每行求和）去掉上下车牌边框、铆钉等干扰，只保留字符所在的行区间。
- 去噪：对二值车牌做小核开运算（如矩形 [1,2]），去掉残留的孤立小点；再对每列求和得到列投影。
- 列扫描：记录“前一列为 0、当前列非 0”为字符起点，连续非零到“下一列为 0”为终点，得到初步字符区间；按宽度阈值过滤：太窄（示例 T=3）的是伪字符，过宽的可能是边框/粘连，剔除或再拆分。
- 修正与标准化：汉字左右结构可能被窄间隙拆成两个小段；若第一、二段间隙≤2 像素，可合并为第一个字符。每个字符裁剪后统一缩放到相同大小（示例 34×56），便于与模板同维比较。

## English

- Re-binarize the cropped grayscale plate with Otsu. Row projection (sum foreground pixels in each row) finds and removes the plate's top/bottom borders and rivets, keeping the band containing characters.
- Denoise with a small opening kernel such as rectangle [1,2] to remove residual isolated dots; sum each column to get the column projection.
- Column scanning: a transition from zero to nonzero marks a character start; continuing nonzero until zero marks its end. Filter intervals by width: too narrow (example T=3) is noise; too wide may be a border or merged symbols, so remove or split.
- Refinement and normalization: left/right components of a Chinese character may be split by a narrow gap; if the gap between the first two runs is ≤2 pixels, merge them. Resize every character to a fixed size (example 34×56) for comparison with templates.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
