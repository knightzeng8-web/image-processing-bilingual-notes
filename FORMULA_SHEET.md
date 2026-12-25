# 公式速查 / Formula Sheet

> 按知识卡编号索引。完整解释、符号与适用条件见对应卡片 / Indexed by card ID; see each card for full notation and conditions.

## 01 · 第1章 数字图像处理概述 / Ch.1 · Overview of Digital Image Processing

- **01-01 · 数字图像与图像数字化 / Digital Image and Digitization** — `f(x, y) is sampled on a grid, and its amplitude is quantized; L = 2^b`  
  [Card / 卡片](./knowledge/01-overview/01-01-digital-image-and-digitization.md)
- **01-02 · 数字图像的类型与存储格式 / Digital Image Types and Storage Formats** — `Gray levels: L = 2^b; RGB with 8 bits per channel: 24 bits/pixel`  
  [Card / 卡片](./knowledge/01-overview/01-02-image-types-and-storage-formats.md)

## 02 · 第2章 图像采集系统 / Ch.2 · Image Acquisition Systems

- **02-02 · 薄透镜成像公式与放大率 / Thin-Lens Equation and Magnification** — `1/f = 1/u + 1/v;  m = v/u = h'/h;  m = f/(u − f);  f = m·u/(1 + m)`  
  [Card / 卡片](./knowledge/02-image-acquisition/02-02-thin-lens-equation-and-magnification.md)
- **02-03 · 视野、工作距离、景深与分辨率校核 / Field of View, Working Distance, Depth of Field, and Resolution Checks** — `FOV_w = sensor_w / m;  FOV_h = sensor_h / m;  pixel size (object side) = FOV / pixel count`  
  [Card / 卡片](./knowledge/02-image-acquisition/02-03-fov-working-distance-and-depth-of-field.md)
- **02-05 · 相机与镜头的选型步骤（计算题模板） / Camera-and-Lens Selection Workflow (Calculation Template)** — `N ≥ FOV / Δ (both axes);  m = f/(u − f);  FOV = sensor/m`  
  [Card / 卡片](./knowledge/02-image-acquisition/02-05-camera-selection-workflow.md)

## 03 · 第3章 数字图像基础 / Ch.3 · Digital Image Fundamentals

- **03-01 · 采样、量化与位深度 / Sampling, Quantization, and Bit Depth** — `L = 2^b;  8-bit grayscale: L = 256`  
  [Card / 卡片](./knowledge/03-digital-image-basics/03-01-sampling-quantization-bit-depth.md)
- **03-02 · 像素的邻域、邻接性与连通性 / Pixel Neighborhoods, Adjacency, Connectivity, and Boundaries** — `N4(x,y) = {(x±1,y),(x,y±1)};  N8 = N4 ∪ ND`  
  [Card / 卡片](./knowledge/03-digital-image-basics/03-02-pixel-adjacency-connectivity-and-boundaries.md)
- **03-03 · 常用的图像距离测度 / Common Distance Measures in Digital Images** — `d_E = √((x−s)²+(y−t)²);  d_4 = |x−s|+|y−t|;  d_8 = max(|x−s|,|y−t|)`  
  [Card / 卡片](./knowledge/03-digital-image-basics/03-03-distance-measures.md)
- **03-04 · 灰度直方图：定义、性质与作用 / Grayscale Histogram: Definition, Properties, and Uses** — `p(r_k) = n_k / N,  Σ_k p(r_k) = 1`  
  [Card / 卡片](./knowledge/03-digital-image-basics/03-04-grayscale-histogram.md)
- **03-05 · 图像质量评价：MSE、PSNR 与 SSIM / Image Quality Assessment: MSE, PSNR, and SSIM** — `MSE = (1/MN)ΣΣ[I(x,y)−K(x,y)]²;  PSNR = 10·log10(MAX²/MSE)`  
  [Card / 卡片](./knowledge/03-digital-image-basics/03-05-image-quality-assessment.md)

## 04 · 第4章 图像预处理技术 / Ch.4 · Image Preprocessing

- **04-01 · 灰度线性变换与分段线性变换 / Linear and Piecewise-Linear Gray-Level Transformations** — `s = a·r + b;  slope of a segment = (s_b − s_a)/(r_b − r_a)`  
  [Card / 卡片](./knowledge/04-preprocessing/04-01-linear-and-piecewise-linear-gray-transformation.md)
- **04-02 · 对数变换、伽马变换与直方图均衡化 / Logarithmic, Gamma, and Histogram-Equalization Transforms** — `s = c·log(1+r);  s = c·r^γ;  s = T(r) = (L−1)·Σ_{j=0}^{r} p(r_j)`  
  [Card / 卡片](./knowledge/04-preprocessing/04-02-nonlinear-transforms-and-histogram-equalization.md)
- **04-03 · 图像几何变换与灰度插值 / Geometric Transformations and Gray-Level Interpolation** — `nearest: 1 point; bilinear: 4 neighbors; bicubic: 16 neighbors`  
  [Card / 卡片](./knowledge/04-preprocessing/04-03-geometric-transforms-and-interpolation.md)
- **04-04 · 空间滤波：卷积、平滑与锐化 / Spatial Filtering: Convolution, Smoothing, and Sharpening** — `g(x,y) = ΣΣ w(s,t)·f(x+s,y+t);  mean/Gaussian = low-pass;  Laplacian/unsharp = high-pass`  
  [Card / 卡片](./knowledge/04-preprocessing/04-04-spatial-filtering.md)
- **04-05 · 二值形态学：腐蚀与膨胀 / Binary Morphology: Erosion and Dilation** — `Erosion: A⊖B = {z | B_z ⊆ A};  Dilation: A⊕B = {z | (B̂)_z ∩ A ≠ ∅}`  
  [Card / 卡片](./knowledge/04-preprocessing/04-05-binary-morphology-erosion-and-dilation.md)
- **04-06 · 开运算、闭运算与击中—击不中变换 / Opening, Closing, and Hit-or-Miss Transform** — `Opening: A∘B = (A⊖B)⊕B;  Closing: A•B = (A⊕B)⊖B`  
  [Card / 卡片](./knowledge/04-preprocessing/04-06-opening-closing-and-hit-or-miss.md)

## 05 · 第7章 图像分割技术 / Ch.7 · Image Segmentation

- **05-01 · 阈值分割：双峰法、迭代法与 Otsu / Thresholding: Bimodal, Iterative, and Otsu Methods** — `Otsu: choose T maximizing σ_B² = w₀·w₁·(μ₀−μ₁)²`  
  [Card / 卡片](./knowledge/05-image-segmentation/05-01-thresholding-bimodal-iterative-otsu.md)
- **05-03 · 四种边缘算子：Roberts、Prewitt、Sobel、Laplacian / Four Edge Operators: Roberts, Prewitt, Sobel, and Laplacian** — `Sobel Gx=[−1 0 1;−2 0 2;−1 0 1], Gy=[−1 −2 −1;0 0 0;1 2 1]; Laplacian H=[0 1 0;1 −4 1;0 1 0]`  
  [Card / 卡片](./knowledge/05-image-segmentation/05-03-roberts-prewitt-sobel-laplacian.md)
- **05-05 · Hough 变换检测直线 / Hough Transform for Line Detection** — `ρ = x·cosθ + y·sinθ`  
  [Card / 卡片](./knowledge/05-image-segmentation/05-05-hough-transform.md)

## 06 · 第8章 图像特征提取与选择 / Ch.8 · Feature Extraction and Selection

- **06-01 · 几何特征：质心、形心与最小二阶矩轴 / Geometric Features: Centroid, Center of Mass, and Axis of Least Second Moment** — `x̄ = (1/N)Σx_i,  ȳ = (1/N)Σy_i;  θ minimizes E(θ)=Σ[−(x_i−x̄)sinθ+(y_i−ȳ)cosθ]²`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-01-geometric-features-position-and-orientation.md)
- **06-02 · 周长、面积与常用形状描述子 / Perimeter, Area, and Common Shape Descriptors** — `circularity = 4πA/P²;  rectangularity = A/A_MBR;  eccentricity = √(1−b²/a²)`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-02-perimeter-area-shape-descriptors.md)
- **06-03 · 链码与边界形状参数 / Chain Code and Boundary Shape Parameters** — `8-direction chain code: P ≈ Ne + √2·No;  circularity = 4πA/P²`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-03-chain-code-boundary-description.md)
- **06-04 · 颜色模型与颜色特征 / Color Models and Color Features** — `CMY: C=1−R, M=1−G, Y=1−B (on [0,1]);  I=(R+G+B)/3;  S=1−3·min(R,G,B)/(R+G+B)`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-04-color-models-and-color-features.md)
- **06-05 · 纹理特征与灰度共生矩阵 / Texture Features and Gray-Level Co-occurrence Matrix** — `Contrast=Σ(i−j)²p_ij; Energy=Σp_ij²; Entropy=−Σp_ij·log p_ij; Homogeneity=Σ p_ij/(1+|i−j|)`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-05-texture-and-gray-level-co-occurrence-matrix.md)
- **06-06 · 主成分分析 PCA 与 KL 变换 / Principal Component Analysis (PCA) and the K-L Transform** — `1) center X_c=X−mean; 2) C=(1/(N−1))X_cᵀX_c; 3) Cw=λw; 4) sort λ↓; 5) contribution=λ_i/Σλ; project Z=X_cW_k`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-06-pca-principal-component-analysis.md)
- **06-07 · 基于分离判据的特征选择：PCA 与有监督判据的区别 / Feature Selection by Separability Criteria: PCA vs Supervised Criteria** — `J = tr(S_b) / tr(S_w); larger J = better separability; S_b = between-class scatter, S_w = within-class scatter`  
  [Card / 卡片](./knowledge/06-feature-extraction/06-07-feature-selection-separability-criteria.md)

## 07 · 第9章 图像匹配 / Ch.9 · Image Matching

- **07-02 · 灰度相关匹配测度：MAD、SAD、SSD、NCC / Gray-Level Matching Measures: MAD, SAD, SSD, and NCC** — `MAD=(1/MN)Σ|S−T|; SAD=Σ|S−T|; SSD=Σ(S−T)²; NCC=max of normalized correlation`  
  [Card / 卡片](./knowledge/07-image-matching/07-02-gray-similarity-measures.md)
- **07-04 · 变换域模板匹配与相位相关 / Transform-Domain Template Matching and Phase Correlation** — `Cross-correlation via FFT: IFFT( F(S)·conj(F(T)) );  Phase correlation: IFFT( (F_S·conj(F_T))/|F_S·conj(F_T)| )`  
  [Card / 卡片](./knowledge/07-image-matching/07-04-transform-domain-and-phase-correlation.md)
- **07-05 · SIFT 算法：定义、作用与四步流程 / SIFT: Definition, Role, and Four-Step Pipeline** — `Descriptor: 4×4 spatial bins × 8 orientation bins = 128-D;  matching: Euclidean distance + ratio test`  
  [Card / 卡片](./knowledge/07-image-matching/07-05-sift.md)
- **07-06 · ORB 算法：检测、描述、匹配全流程 / ORB: Complete Detection, Description, and Matching Pipeline** — `oFAST + rBRIEF → Hamming distance → RANSAC homography; θ = atan2(m01, m10)`  
  [Card / 卡片](./knowledge/07-image-matching/07-06-orb-pipeline.md)

## 08 · 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

- **08-02 · 光流法的核心假设与光流约束方程 / Optical Flow: Core Assumptions and Constraint Equation** — `Brightness constancy + small motion ⇒ I_x·u + I_y·v + I_t = 0, with u=dx/dt, v=dy/dt`  
  [Card / 卡片](./knowledge/08-motion-analysis/08-02-optical-flow-constraint-equation.md)
- **08-03 · 孔径问题、Horn–Schunck 全局平滑与 Lucas–Kanade 局部约束 / Aperture Problem, Horn–Schunck Global Smoothness, and Lucas–Kanade Local Least Squares** — `Only normal component visible: V⊥ = −I_t / √(I_x²+I_y²);  LK: [u v]ᵀ = (Aᵀ A)⁻¹ Aᵀ b`  
  [Card / 卡片](./knowledge/08-motion-analysis/08-03-aperture-problem-horn-schunck-lucas-kanade.md)
- **08-04 · 基于匹配的运动分析：约束、代价函数与动态规划 / Matching-Based Motion Analysis: Constraints, Cost Function, and Dynamic Programming** — `Cost = |Δd| + λ·|κ₂−κ₁| + η·|n−n_p|;  DP complexity O(MN)`  
  [Card / 卡片](./knowledge/08-motion-analysis/08-04-matching-based-motion-analysis.md)

## 09 · 补充② 变形模型技术 / Supplement · Deformable Models

- **09-02 · Snake 主动轮廓模型：内部能量与外部能量 / Snake Active Contour: Internal and External Energy** — `E = ∫[E_int(c(s)) + E_ext(c(s))] ds;  E_int = ½[α|c′|² + β|c″|²];  E_ext = E_image + E_con`  
  [Card / 卡片](./knowledge/09-deformable-models/09-02-snake-internal-and-external-energy.md)
- **09-03 · Snake 的三种求解方法与视频追踪三步走 / Solving Snake: Three Optimization Methods and Three-Step Temporal Tracking** — `Variational Euler–Lagrange: α·c″ − β·c″″ − ∇E_ext = 0;  greedy local update over a small neighborhood`  
  [Card / 卡片](./knowledge/09-deformable-models/09-03-snake-optimization-and-temporal-tracking.md)
- **09-04 · 三维变形曲面：超二次曲面 SQ、扩展 ESQ 与能量 EOF / 3-D Deformable Surfaces: Superquadrics (SQ), Extended SQ, and EOF** — `SQ has 5 shape parameters: αx, αy, αz, ε1, ε2;  fitting error EOF = Σ[F(x_i,y_i,z_i) − 1]²`  
  [Card / 卡片](./knowledge/09-deformable-models/09-04-superquadrics-esq-and-eof.md)

## 10 · 补充③ 车牌识别工程示例 / Supplement · License Plate Recognition Example

- **10-02 · 车牌示例：预处理与车牌定位 / Plate Example: Preprocessing and License Plate Localization** — `gray stretch: g = 255·(f−min)/(max−min);  region filter: area>1500, 2<w/h<6, fill>0.25 (example parameters at 400-px scale)`  
  [Card / 卡片](./knowledge/10-license-plate/10-02-plate-preprocessing-and-localization.md)
- **10-03 · 车牌示例：字符分割、投影与归一化 / Plate Example: Character Segmentation, Projection, and Normalization** — `Row projection: sum binary foreground along rows → find character band; column projection: find zero/nonzero runs → characters`  
  [Card / 卡片](./knowledge/10-license-plate/10-03-plate-character-segmentation.md)
- **10-04 · 车牌示例：字符特征与模板匹配识别 / Plate Example: Character Features and Template-Matching Recognition** — `Feature vector = 4 geometric + 8 horizontal projection + 8 vertical projection = 20-D;  similarity = cosine = (f·t)/(|f||t|)`  
  [Card / 卡片](./knowledge/10-license-plate/10-04-plate-features-and-recognition.md)
