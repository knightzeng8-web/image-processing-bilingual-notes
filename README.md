# 图像处理与模式识别 · 中英双语知识点

## Image Processing & Pattern Recognition · Bilingual Knowledge Points

> 把课程的纯知识笔记拆成 **55 张独立知识卡**，每张中英对照，便于逐点自测、背专业英语和查漏补缺。
> A structured set of **55 atomic knowledge cards**, each written in Chinese and English for self-testing, terminology practice, and quick revision.

**范围 / Scope:** 数字图像处理概述 · 图像采集 · 数字图像基础 · 图像预处理 · 图像分割 · 特征提取与选择 · 图像匹配 · 运动图像序列分析 · 变形模型 · 车牌识别示例

**A note on the source / 来源说明:** 由个人课程复习笔记（纯知识版）重新拆分改写而成，不是官方教材或老师发布的官方资料；公式采用常用约定，不同教材可能有符号/分母差异。内容用于学习交流，考试范围以任课教师最新通知为准。

---

## 目录 / Contents

| # | 模块 / Module | 课本 / Source | 知识点 | 学习阶段 |
|---|---|---|---|---|
| 01 | [第1章 数字图像处理概述](./knowledge/01-overview/README.md)<br>[Ch.1 · Overview of Digital Image Processing](./knowledge/01-overview/README.md) | 第1章 | 4 | `foundation` |
| 02 | [第2章 图像采集系统](./knowledge/02-image-acquisition/README.md)<br>[Ch.2 · Image Acquisition Systems](./knowledge/02-image-acquisition/README.md) | 第2章 | 5 | `core` |
| 03 | [第3章 数字图像基础](./knowledge/03-digital-image-basics/README.md)<br>[Ch.3 · Digital Image Fundamentals](./knowledge/03-digital-image-basics/README.md) | 第3章 | 6 | `core` |
| 04 | [第4章 图像预处理技术](./knowledge/04-preprocessing/README.md)<br>[Ch.4 · Image Preprocessing](./knowledge/04-preprocessing/README.md) | 第4章 | 6 | `core` |
| 05 | [第7章 图像分割技术](./knowledge/05-image-segmentation/README.md)<br>[Ch.7 · Image Segmentation](./knowledge/05-image-segmentation/README.md) | 第7章 | 6 | `core` |
| 06 | [第8章 图像特征提取与选择](./knowledge/06-feature-extraction/README.md)<br>[Ch.8 · Feature Extraction and Selection](./knowledge/06-feature-extraction/README.md) | 第8章 | 7 | `core` |
| 07 | [第9章 图像匹配](./knowledge/07-image-matching/README.md)<br>[Ch.9 · Image Matching](./knowledge/07-image-matching/README.md) | 第9章 | 7 | `core` |
| 08 | [补充① 运动图像序列分析](./knowledge/08-motion-analysis/README.md)<br>[Supplement · Motion Image Sequence Analysis](./knowledge/08-motion-analysis/README.md) | 补充 | 5 | `supplement` |
| 09 | [补充② 变形模型技术](./knowledge/09-deformable-models/README.md)<br>[Supplement · Deformable Models](./knowledge/09-deformable-models/README.md) | 补充 | 4 | `supplement` |
| 10 | [补充③ 车牌识别工程示例](./knowledge/10-license-plate/README.md)<br>[Supplement · License Plate Recognition Example](./knowledge/10-license-plate/README.md) | 补充 | 5 | `application` |
| | **Total / 合计** | | **55** | |

---

## 怎么用 / How to use

1. **先看索引**：从上面的目录进入每章 `README.md`，浏览该章知识点列表。
2. **逐张自测**：打开一张卡片，先遮住 English 或中文，尝试用自己的话解释、默写公式，再对照另一种语言。
3. **练公式**：打开 [FORMULA_SHEET.md](./FORMULA_SHEET.md)，按卡片编号回查推导和使用条件。
4. **查术语**：打开 [GLOSSARY.md](./GLOSSARY.md) 做中英术语互译。
5. **程序化使用**：所有卡片都在 [data/knowledge-points.json](./data/knowledge-points.json)，含 `id / chapter / slug / title_zh / title_en / tags / zh / en / formula` 字段，可用来做 Anki、测验或搜索。

---

## 建议学习路线 / Suggested learning path

`01 概述 → 02 采集 → 03 图像基础 → 04 预处理 → 05 图像分割 → 06 特征 → 07 匹配 → 08 运动分析 → 09 变形模型 → 10 车牌示例`

- **先打基础**：01–03（概念、相机与采样量化、直方图与距离）。
- **计算与分割重点**：04 的形态学、05 的四种边缘算子；公式默写优先看 `calculation` 标签卡片。
- **特征与匹配**：06 的 PCA 手算、07 的 ORB 流程与模板匹配测度。
- **补充与综合**：08 光流/匹配对比、09 Snake 能量、10 车牌七步流程；最后用 FORMULA_SHEET 与 GLOSSARY 整体过一遍。

---

## 标签 / Tags

`formula` (14) · `matching` (11) · `calculation` (8) · `features` (8) · `segmentation` (6) · `motion` (5) · `deformable` (5) · `license-plate` (5) · `geometry` (4) · `optical-flow` (4) · `definition` (3) · `workflow` (3) · `morphology` (3) · `pca` (3) · `overview` (3) · `snake` (3) · `bit-depth` (2) · `optics` (2)

*共 114 个标签；完整列表见 `data/knowledge-points.json`。*

---

## 仓库结构 / Repository layout

```text
image-processing-bilingual-notes/
├── README.md                     # this index / 本索引
├── FORMULA_SHEET.md              # bilingual formula quick reference
├── GLOSSARY.md                   # Chinese–English terminology
├── knowledge/
│   ├── 01-overview/README.md     # chapter index + one Markdown file per knowledge point
│   ├── ...
│   └── 10-license-plate/README.md
├── data/
│   ├── chapters.json             # chapter metadata
│   ├── points/01.json ... 10.json # editable source cards
│   └── knowledge-points.json     # generated combined dataset
└── scripts/build_repo.py         # regenerates all Markdown from data/
```

## 贡献与纠错 / Contributing

发现翻译、公式或表述错误时欢迎提 Issue 或 Pull Request。修改 `data/points/*.json` 后运行：

```bash
python scripts/build_repo.py
```

即可重新生成知识卡、章节索引、公式速查和合并数据。若修改了 `GLOSSARY.md`，它不依赖生成脚本。

---

*Bilingual study notes for learning and discussion. / 仅供学习交流。*
