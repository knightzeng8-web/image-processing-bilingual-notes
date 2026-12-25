# 10-05 · 车牌示例：后处理、异常兜底与设计要点 / Plate Example: Post-processing, Fallbacks, and Design Takeaways

[← 补充③ 车牌识别工程示例](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 10 — 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

**Tags / 标签：** `license-plate` · `postprocessing` · `design`

## 中文

- 后处理与输出：按车牌号长度和字符规则做基本校验（示例将结果截断到 7 位），空结果输出“无法识别”或异常兜底；可视化定位框、裁剪车牌、二值化去边图、分割出的字符和最终识别文本，便于调试和报告展示。
- 工程提升：视频序列可加入多帧投票、置信度阈值、人工复核；模板库为空时示例会生成占位模板以保证流程能跑通，真实系统需准备完整字符模板库。
- 设计要点：①先统一尺度再做形态学与面积阈值，否则不同分辨率下参数失效；②定位用原图裁剪，不能直接用被闭运算填充的掩膜分割字符；③特征提取方式必须对模板和待识别样本完全一致；④参数（面积阈值、结构元素尺寸、字符宽/高）与数据尺度相关，应可配置。
- 对应知识：采集/预处理→第2–4章（光照、灰度化、灰度拉伸、二值化、Canny、形态学开闭）；定位与分割→第7章（阈值、边缘、形态学、连通域、投影）；特征→第8章（几何、PCA、特征选择）；识别→第9章（模板匹配、相似度）。答题先写七步主线，再按题目追问展开某一步。

## English

- Post-processing: basic rule checks on plate length and characters (the example truncates to 7 characters), fallback output such as “unrecognized” for empty results. Visualize the bounding box, cropped plate, de-bordered binary image, segmented characters, and final text for debugging and reporting.
- Engineering extensions: multi-frame voting, confidence thresholds, and human verification for video; if the template directory is empty, placeholder templates keep the demo running, but a real system needs a complete character gallery.
- Design lessons: (1) normalize scale before morphology and area thresholds, otherwise parameters fail at other resolutions; (2) crop from the original image—do not segment characters from the closed mask where gaps were filled; (3) features for templates and queries must be extracted identically; (4) area thresholds, SE sizes, and character width/height are scale-dependent and should be configurable.
- Mapped knowledge: acquisition/preprocessing → Chapters 2–4 (illumination, grayscale, stretching, binarization, Canny, morphology); localization/segmentation → Chapter 7 (threshold, edges, morphology, connected components, projection); features → Chapter 8 (geometry, PCA, selection); recognition → Chapter 9 (template matching, similarity). Answer with the seven-step line first, then expand the requested step.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
