# 10-01 · 车牌识别示例：七步总体流程 / License Plate Example: Seven-Step Overall Pipeline

[← 补充③ 车牌识别工程示例](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 10 — 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

**Tags / 标签：** `license-plate` · `workflow` · `application`

## 中文

- 车牌识别把第2–9章的图像采集、预处理、分割、特征提取、特征选择、匹配识别串成一个工程示例。七步主线：①图像获取 → ②图像预处理 → ③车牌定位 → ④字符分割 → ⑤特征提取与选择 → ⑥图像匹配/字符识别 → ⑦后处理与结果输出。
- ①图像获取：读入车牌照片/视频帧；统一尺寸（示例把最大边缩到约 400 像素，双三次插值），使形态学窗口和面积阈值不受原图分辨率影响，并降低计算量。
- ②预处理：彩色转灰度 → 灰度拉伸增强对比度 → 开运算差分等增强突变/暗细节 → 阈值二值化 → Canny 提取边缘 → 形态学闭/开操作连接字符、去噪、抑制车体背景。目的：让车牌区域成为显著、连通的候选块。
- ③车牌定位 → ④字符分割 → ⑤特征 → ⑥模板匹配 → ⑦后处理：后面各卡片展开。车牌示例同时是综合流程题的模板：每步答“做什么—用什么方法—为什么—对应哪章知识”。

## English

- The license-plate example links acquisition, preprocessing, segmentation, feature extraction/selection, and matching from Chapters 2–9 into one engineering pipeline. Seven steps: (1) image acquisition → (2) preprocessing → (3) plate localization → (4) character segmentation → (5) feature extraction and selection → (6) matching/character recognition → (7) post-processing and output.
- (1) Acquisition: read a plate photo/video frame; normalize size (the example limits the longest side to about 400 pixels with bicubic interpolation) to reduce computation and keep morphology windows/area thresholds independent of original resolution.
- (2) Preprocessing: RGB to gray → gray stretching for contrast → opening-based differencing to highlight abrupt details → binary thresholding → Canny edges → morphological closing/opening to connect characters, remove noise, and suppress car-body background. Goal: make the plate a salient connected candidate.
- (3) Localization → (4) character segmentation → (5) features → (6) template matching → (7) post-processing are detailed in the following cards. This example is also a template for comprehensive workflow answers: for each step state what is done, the method, why, and the corresponding chapter.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
