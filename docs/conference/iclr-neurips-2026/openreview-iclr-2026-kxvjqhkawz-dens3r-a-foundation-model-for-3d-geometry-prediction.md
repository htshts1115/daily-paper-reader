---
title: "Dens3R: A Foundation Model for 3D Geometry Prediction"
title_zh: Dens3R：用于三维几何预测的基础模型
authors: "Xianze Fang, Jingnan Gao, Zhe Wang, Zhuo Chen, Xingyu Ren, Jiangjing Lyu, Qiao-Mu Ren, Zhonglei Yang, Xiaokang Yang, Yichao Yan, chengfei lv"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=kxVjQhkAWz"
tags: ["query:mono-depth"]
score: 8.0
evidence: 联合稠密几何基础模型，将深度与法线、点图联合回归
tldr: 现有稠密三维重建方法通常只预测单一几何量，深度、法线与点图分别估计时难以保证一致性，限制了精度与实用性。本文提出 Dens3R 三维基础模型，显式建模不同几何属性间的结构耦合，实现联合稠密几何回归。该模型可适配多种下游几何预测任务，在统一框架下提升了几何预测的一致性与可用性，为深度等几何量的基础模型化提供了新思路。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 现有方法多单独预测深度等几何量，缺乏一致性约束，限制精度与实用性。
method: 提出 Dens3R 基础模型，显式建模深度、法线与点图之间的结构耦合并进行联合回归。
result: 摘要显示该统一框架可适配多种稠密几何预测任务并提升几何一致性。
conclusion: 联合几何建模有助于构建通用的三维几何基础模型。
---

## Abstract
Recent advances in dense 3D reconstruction have led to significant progress, yet achieving accurate unified geometric prediction remains a major challenge. Most existing methods are limited to predicting a single geometry quantity from input images. However, geometric quantities such as depth, surface normals, and point maps are inherently correlated, and estimating them in isolation often fails to ensure consistency, thereby limiting both accuracy and practical applicability. This motivates us to explore a unified framework that explicitly models the structural coupling among different geometric properties to enable joint regression. In this paper, we present Dens3R, a 3D foundation model designed for joint geometric dense prediction and adaptable to a wide range of downstream tasks. Dens3R adopts a two-stage training framework to progressively build a pointmap representation that is both generalizable and intrinsically invariant. Specifically, we design a lightweight shared encoder-decoder backbone and introduce position-interpolated rotary positional encoding to maintain expressive power while enhancing robustness to high-resolution inputs. By integrating image-pair matching features with intrinsic invariance modeling, Dens3R accurately regresses multiple geometric quantities such as surface normals and depth, achieving consistent geometry perception from single-view to multi-view inputs. Additionally, we propose a post-processing pipeline that supports geometrically consistent multi-view inference. Extensive experiments demonstrate the superior performance of Dens3R across various tasks and highlight its potential for broader applications.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
联合稠密几何基础模型，将深度与法线、点图联合回归。

### 2. 核心内容
现有稠密三维重建方法通常只预测单一几何量，深度、法线与点图分别估计时难以保证一致性，限制了精度与实用性。本文提出 Dens3R 三维基础模型，显式建模不同几何属性间的结构耦合，实现联合稠密几何回归。该模型可适配多种下游几何预测任务，在统一框架下提升了几何预测的一致性与可用性，为深度等几何量的基础模型化提供了新思路。

### 3. 对应检索需求
depth foundation model。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=kxVjQhkAWz](https://openreview.net/forum?id=kxVjQhkAWz)
