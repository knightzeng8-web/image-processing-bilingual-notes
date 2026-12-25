# 10-04 · 车牌示例：字符特征与模板匹配识别 / Plate Example: Character Features and Template-Matching Recognition

[← 补充③ 车牌识别工程示例](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 10 — 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

**Tags / 标签：** `license-plate` · `features` · `pca` · `matching` · `cosine`

> **Formula / 公式：** `Feature vector = 4 geometric + 8 horizontal projection + 8 vertical projection = 20-D;  similarity = cosine = (f·t)/(|f||t|)`

## 中文

- 字符预处理并标准化后提特征。示例共 20 维：4 维几何特征——面积、周长（bwperim）、高宽比（w/h）、填充度（面积/(h×w)）；16 维投影特征——水平投影 8 维 + 垂直投影 8 维（把每行/每列前景数压缩成一维向量）。
- 特征归一化：对 20 维向量做 L2 归一化 f/||f||，消除量纲和长度差异，使点积等于余弦相似度。
- PCA：示例实现了用 PCA 保留约 95% 累计贡献率的主成分，用于去冗余/降维；但注意最终示例匹配实际用的是 20 维原始特征。若用 PCA 后的特征匹配，必须用同一均值/投影矩阵同时变换模板和待识别字符。
- 识别：将每个待识别字符的 20 维特征与模板库中每个字符模板的特征计算余弦相似度 `cosθ = f·t/(||f||·||t||)`，取相似度最大的模板标签作为识别结果；模板库通常包含数字 0–9、字母 A–Z 和汉字省份字符。匹配本质是最近邻模板匹配。

## English

- After normalization, extract features. The example uses 20-D: four geometric features—area, perimeter (bwperim), aspect ratio w/h, and fill ratio area/(h·w); and 16 projection features—8 horizontal + 8 vertical projection values (foreground counts along rows/columns compressed to a vector).
- Normalize the 20-D feature to unit L2 norm f/||f||, removing magnitude/scale effects so the dot product equals cosine similarity.
- PCA: the example includes PCA keeping about 95% cumulative energy for redundancy reduction; note that the final matching actually uses the raw 20-D features. If PCA is used for matching, transform templates and query characters with the same mean and projection matrix.
- Recognition: compute cosine similarity cosθ=f·t/(||f||·||t||) between each query character and every template; choose the template with maximum similarity. The gallery normally contains digits 0–9, letters A–Z, and Chinese province characters. It is nearest-neighbor template matching.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
