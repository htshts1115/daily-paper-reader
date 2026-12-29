---
title: "DepthLM: Metric Depth from Vision Language Models"
title_zh: DepthLM：基于视觉语言模型的度量深度估计
authors: "Zhipeng Cai, Ching-Feng Yeh, Hu Xu, Zhuang Liu, Gregory P. Meyer, Xinjie Lei, Changsheng Zhao, Shang-Wen Li, Vikas Chandra, Yangyang Shi"
date: 2026
publication_date: 2026
publication_date_precision: year
publication_date_source: conference year only; exact release date unverified
publication_date_kind: unknown
pdf: "https://openreview.net/pdf?id=ObFVZGnSFN"
tags: ["query:mono-depth"]
score: 9.0
evidence: 利用视觉语言模型和稀疏文本监督实现逐像素度量深度估计
tldr: 现有视觉语言模型在语义理解上表现突出，却仍难以从二维图像理解三维结构，而专用深度模型虽精度高却依赖特定架构与损失函数。本文提出 DepthLM，以逐像素度量深度估计为代表任务，探索视觉语言模型能否在不改动架构和损失的情况下达到专家级精度。研究发现，基于文本监督的稀疏标签微调足以激活模型较强的三维深度理解能力。该结果说明通用视觉语言模型可以成为度量深度估计的有效载体。
source: ICLR-2026-Accepted
selection_source: conference_retrieval
motivation: 视觉语言模型擅长语义理解但三维感知不足，而专用度量深度模型又依赖特定架构和损失函数。
method: 以逐像素度量深度估计为任务，采用基于文本监督的稀疏标签对视觉语言模型进行微调，不改动模型架构。
result: 实验表明稀疏标签的文本监督微调即可让视觉语言模型获得较强的三维理解与专家级度量深度精度。
conclusion: 该工作证明通用视觉语言模型无需专门架构或损失即可完成高精度度量深度估计。
---

## Abstract
Vision language models (VLMs) can flexibly address various vision tasks through text interactions. Although successful in semantic understanding, state-of-the-art VLMs including GPT-5 still struggle in understanding 3D from 2D inputs. On the other hand, expert pure vision models achieve super-human accuracy in metric depth estimation, a key 3D understanding task. However, they require task-specific architectures and losses. Such difference motivates us to ask: Can VLMs reach expert-level accuracy without architecture or loss change? We take per-pixel metric depth estimation as the representative task and show that the answer is yes! Surprisingly, comprehensive analysis shows that text-based supervised-finetuning with sparse labels is sufficient for VLMs to unlock strong 3D understanding, no dense prediction head or complex regression/regularization loss is needed. The bottleneck lies in pixel reference and cross-dataset camera ambiguity, which we address through visual prompting and intrinsic-conditioned augmentation. With much smaller models, our method DepthLM surpasses the accuracy of most advanced VLMs by over 2x, making VLMs for the first time comparable with pure vision models. The simplicity of DepthLM also enables a single VLM to cover various 3D tasks beyond metric depth. Code and model are available at https://github.com/facebookresearch/DepthLM_Official.

---

## 论文详细总结（自动生成）

### 1. 检索相关性
利用视觉语言模型和稀疏文本监督实现逐像素度量深度估计。

### 2. 核心内容
现有视觉语言模型在语义理解上表现突出，却仍难以从二维图像理解三维结构，而专用深度模型虽精度高却依赖特定架构与损失函数。本文提出 DepthLM，以逐像素度量深度估计为代表任务，探索视觉语言模型能否在不改动架构和损失的情况下达到专家级精度。研究发现，基于文本监督的稀疏标签微调足以激活模型较强的三维深度理解能力。该结果说明通用视觉语言模型可以成为度量深度估计的有效载体。

### 3. 对应检索需求
metric depth estimation。

### 4. 来源与原文
- Source：ICLR-2026-Accepted
- OpenReview：[https://openreview.net/forum?id=ObFVZGnSFN](https://openreview.net/forum?id=ObFVZGnSFN)
