---
title: "LaRI: Layered Ray Intersections for Single-view 3D Geometric Reasoning"
title_zh: LaRI：用于单视图3D几何推理的分层射线交点
authors: "Rui Li, Biao Zhang, Zhenyu Li, Federico Tombari, Peter Wonka"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf/81e4c1ee701d165b0e030660757cf3a56b5dcd34.pdf"
tags: ["query:mono-depth"]
score: 6.0
evidence: 单图分层点图用于可见表面之外的遮挡几何推理
tldr: 针对传统深度估计只能恢复可见表面的局限，提出分层射线交点方法，用分层点图预测相机射线穿过的多个表面，并预测射线停止索引以识别有效像素与层。方法单次前馈即可完成完整场景重建，无需神经隐式表示或迭代细化。作者构建了标注数据集进行评估，结果显示在遮挡几何推理上高效且视角对齐，可支撑物体级与场景级任务。
source: ICML-2026-Accepted
selection_source: conference_retrieval
motivation: 传统深度估计只能恢复可见表面，难以推理被遮挡的几何结构。
method: 提出分层射线交点方法，用分层点图预测射线穿过的多个表面并预测射线停止索引。
result: 单次前馈即可完成完整场景重建，无需隐式表示或迭代细化。
conclusion: 为单视图遮挡几何推理与物体、场景级任务提供高效基础。
---

## Abstract
We present Layered Ray Intersections (LaRI), a fully supervised method for occluded geometry reasoning from a single image. Unlike conventional depth estimation, which is limited to visible surfaces, LaRI predicts multiple surfaces intersected by the camera rays using layered point maps. Compared to the existing approaches that leverage neural implicit representations or iterative refinement, LaRI achieves complete scene reconstruction in one feed-forward pass, enabling efficient and view-aligned geometric reasoning to underpin both object-level and scene-level tasks. We further propose to predict the ray stopping index, which identifies valid intersecting pixels and layers from LaRI's output. To better underpin and evaluate this task, we build an annotation pipeline using rendering engines, construct annotations for five public datasets, including synthetic and real-world data covering 3D objects and scenes. As a generic method, LaRI's performance is validated in object-level and scene-level reconstruction tasks.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
单图分层点图用于可见表面之外的遮挡几何推理。

### 2. 核心内容
针对传统深度估计只能恢复可见表面的局限，提出分层射线交点方法，用分层点图预测相机射线穿过的多个表面，并预测射线停止索引以识别有效像素与层。方法单次前馈即可完成完整场景重建，无需神经隐式表示或迭代细化。作者构建了标注数据集进行评估，结果显示在遮挡几何推理上高效且视角对齐，可支撑物体级与场景级任务。

### 3. 对应检索需求
monocular depth estimation。

### 4. 来源与原文
- Source：ICML-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=YqD2yRftiR](https://openreview.net/forum?id=YqD2yRftiR)
