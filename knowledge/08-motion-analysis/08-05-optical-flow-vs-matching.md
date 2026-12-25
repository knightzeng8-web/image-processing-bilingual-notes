# 08-05 · 光流法与匹配法的比较 / Optical Flow vs Feature Matching: A Comparison

[← 补充① 运动图像序列分析](README.md) · [All modules / 全部模块](../../README.md)

**Module / 模块：** 08 — 补充① 运动图像序列分析 / Supplement · Motion Image Sequence Analysis

**Tags / 标签：** `motion` · `comparison` · `optical-flow` · `matching`

## 中文

- 输出：光流法输出稠密、逐像素的速度场，可直接描述连续形变；匹配法输出稀疏特征运动向量，只给被匹配点的位移。
- 前提与鲁棒性：光流依赖亮度恒定、小运动、空间平滑，对噪声、光照变化和大位移敏感；匹配法依赖可重复检测的稳定特征和正确约束，对整体亮度变化更稳健、能跨越大位移，但特征断裂/分叉/误检会直接传递。
- 计算量：光流要逐像素迭代并计算梯度，计算量大；匹配法只对特征点计算，相对较小，但搜索范围大时也会增加。
- 适用场景：光流适合纹理丰富、帧间小位移、连续非刚性形变的血管造影/自然视频；匹配法适合纹理稀疏或大位移的医学造影、心脏跳动、高速车辆、刚体跟踪。实际系统可结合：先用匹配得到稀疏可靠向量作为种子，再约束光流得到稠密场。

## English

- Output: optical flow yields a dense per-pixel velocity field that directly describes continuous deformation; matching yields sparse feature motion vectors only for matched points.
- Assumptions and robustness: flow relies on brightness constancy, small motion, and spatial smoothness; it is sensitive to noise, illumination changes, and large displacement. Matching relies on repeatable features and correct matching constraints; it tolerates global brightness changes and large displacement, but broken, false, or branching features propagate errors.
- Computation: optical flow computes gradients and iterates at every pixel—expensive; matching only processes feature points, often cheaper, though a large search range increases cost.
- Use cases: flow suits texture-rich, small-interframe-motion, continuous nonrigid deformation (angiography, natural video). Matching suits sparse texture or large displacement (contrast angiography, beating heart, fast vehicles, rigid tracking). Hybrid systems use reliable sparse matches as seeds to regularize dense flow.

---

[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)
