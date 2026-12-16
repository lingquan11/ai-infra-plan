<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->

[English](#english) | [中文](#中文)

## English

# AI Infra 36-Week Study Plan

> From Linux and PyTorch basics to GPU kernels, distributed training, inference serving, and GPU clusters.

![AI Infra](https://img.shields.io/badge/AI_Infra-111111?style=flat-square) ![License: MIT](https://img.shields.io/badge/License:_MIT-555555?style=flat-square)

[Open the web planner](https://lingquan11.github.io/ai-infra-plan/) (in Chinese) to check off progress, keep weekly notes, and copy any lab prompt into Muse for step-by-step coaching.

## About

The 36 weeks are organized into 5 chapters, plus one optional 2-week detour. Each week follows the same four-step loop: read the Chinese AIInfraGuide articles for intuition, study the paired university lectures for depth, build and optimize one recurring model in the labs, and test your understanding with weekend self-check questions. Every chapter directory has three parts: lectures (`lecture/`), labs (`lab/`), and a showcase (`showcase/`). Weekly lecture notes, lab specs, and the web planner are written in Chinese.

[Chapter Overview](#chapter-overview) · [Learning Path](#learning-path) · [Learning Map](#learning-map-time-and-difficulty) · [Showcase](#showcase) · [Getting Started](#getting-started)

## Chapter Overview

| Chapter | Weeks | Theme | What You Will Learn | Deliverables |
|---|---|---|---|---|
| [Chapter 1 Foundations](01-prep/) | 1–8 | Getting started with Linux, PyTorch, and Transformers | Linux and remote development, autograd and PyTorch, language models from bigram to GPT, byte-level BPE tokenization | Character-level GPT, from-scratch BPE tokenizer, initial performance logs |
| [Chapter 2 Training Track](02-train/) | 9–21 | Stanford CS336 Assignments 1 & 2: taking one model from scratch to distributed training | Transformer LM implementation from scratch, GPU profiling and roofline analysis, CUDA / Triton / FlashAttention-2 kernels, DDP, FSDP, tensor and pipeline parallelism | Complete Transformer LM, custom FlashAttention-2 and DDP, 1-to-N GPU scaling curves |
| [Chapter 3 Inference & Serving](03-infer/) | 22–29 | CMU 11-868 lectures + building an inference engine for your trained model | KV cache and prefill / decode, continuous batching, PagedAttention, weight quantization, speculative decoding, serving and load testing | Inference engine with paged KV cache and continuous batching, plus a load-test report |
| [Chapter 4 Clusters & Platforms](04-cluster/) | 30–34 | ZOMI AIInfra: networking, storage, scheduling, and monitoring | Cluster networking and collectives, distributed checkpoints, Docker and Kubernetes, GPU scheduling, monitoring and fault recovery | K8s-hosted inference service, queued training and autoscaled serving, monitored training-to-serving pipeline |
| [Chapter 5 Capstone](05-capstone/) | 35–36 | Technical report + first open-source PR | Synthesizing performance logs into a technical report, choosing a specialization, submitting an open-source PR | End-to-end technical report, first open-source PR |

## Learning Path

1. **[Foundations](01-prep/)** (Weeks 1–8): Getting started with Linux, PyTorch, and Transformers
   - Exit check: Week 8 — see "本章收获" (chapter takeaways, in Chinese) in [Chapter 1](./01-prep/)
   - Bridge question: You know how to turn these optimizations on, but how do they work under the hood? The training track builds them one by one.
2. **[Training Track](02-train/)** (Weeks 9–21): Stanford CS336 Assignments 1 & 2: taking one model from scratch to distributed training
   - Bridge question: Why is the decode-stage bottleneck in inference completely different from training?
3. **[Inference & Serving](03-infer/)** (Weeks 22–29): CMU 11-868 lectures + building an inference engine for your trained model
   - Bridge question: When training jobs and inference services share a cluster, how do you schedule GPUs between them?
4. **[Clusters & Platforms](04-cluster/)** (Weeks 30–34): ZOMI AIInfra: networking, storage, scheduling, and monitoring
5. **[Capstone](05-capstone/)** (Weeks 35–36): Technical report + first open-source PR

## Learning Map: Time and Difficulty

| Chapter | Weeks | Estimated Time | Difficulty | Prerequisites | Weeks Needing a GPU | Relation to Later Chapters |
|---|---|---|---|---|---|---|
| Chapter 1 | 8 | 88–108h | ★☆☆ | Command-line basics; able to read Python | Week 8 | Pass the Week 8 exit check before starting Chapter 2 |
| Chapter 2 | 13 | 142–177h (optional weeks counted separately, buffer weeks as needed) | ★★★ | Chapter 1 exit check | Weeks 13–14, 18–20 | Chapter 3 builds an inference engine for the model you train here |
| Chapter 3 | 8 | 82–102h (buffer weeks as needed) | ★★★ | Chapter 2 | — | Chapter 4 deploys this inference service on a Kubernetes cluster |
| Chapter 4 | 5 | 54–66h | ★★☆ | Chapters 2 and 3 | Weeks 30, 32–33 | Performance logs from Chapters 2–4 feed into the Chapter 5 technical report |
| Chapter 5 | 2 | 20–30h | ★★☆ | Chapters 1–4 | — | — |

> Planned weekly hours add up to roughly 386–483 hours, excluding on-demand buffer weeks and the optional 2-week detour. Hardware requirements for each week appear at the top of its lab file.

## Showcase

Completed 0 / 37 modules (36 core weeks + 1 optional detour).

```
Chapter 1 Foundations           ░░░░░░░░░░  0/8
Chapter 2 Training Track        ░░░░░░░░░░  0/14
Chapter 3 Inference & Serving   ░░░░░░░░░░  0/8
Chapter 4 Clusters & Platforms  ░░░░░░░░░░  0/5
Chapter 5 Capstone              ░░░░░░░░░░  0/2
```

No results yet. After finishing a week, add a result directory under that chapter's `showcase/` following the format in the [Chapter 1 showcase](01-prep/showcase/README.md) (in Chinese).

## Getting Started

1. Open the [web planner](https://lingquan11.github.io/ai-infra-plan/) and start at Week 1, or read [Chapter 1](01-prep/) directly in the repository
2. Follow four steps each week: read the AIInfraGuide articles in `lecture/` → study the course material → complete the tasks in `lab/` (in the web planner, click "复制给 Muse" to copy a guided coaching prompt) → answer the weekend self-check questions
3. Create your main code repository in Week 2; all code from later weeks lives there
4. After finishing each week, add your write-up to that chapter's `showcase/` and run `python scripts/build_docs.py`

## Prerequisites

- A computer with internet access (on Windows, Week 1 sets up WSL2 + Ubuntu)
- Basic Python reading and writing skills
- Hourly cloud GPU rentals starting in Week 8 (exact GPU needs are listed at the top of each lab file)

## Maintenance

- To update the curriculum, edit `plan.json` (which also drives `index.html`), then run `python scripts/build_docs.py` to regenerate every Markdown file; CI runs `--check` and fails if generated docs are out of sync
- Only the weekly result directories under `<chapter>/showcase/` and personal notes under `<chapter>/lecture/notes/` are written by hand

## Repository Layout

```text
ai-infra-plan/
├── README.md               # Course home page (generated)
├── index.html              # Web planner: progress checkboxes, notes, copy prompt to Muse
├── plan.json               # Canonical curriculum data (edit here)
├── 01-prep/ … 05-capstone/ # One directory per chapter
│   ├── README.md           # Chapter guide (generated)
│   ├── lecture/README.md   # Weekly readings and lectures (generated)
│   ├── lab/                # One lab file per week (generated)
│   └── showcase/           # Index README (generated) + one result directory per week (hand-written)
└── scripts/build_docs.py   # Generates the docs above from plan.json and showcase/
```

> Course links follow the 2025–2026 academic year and were verified in November 2026; check official course websites for annual updates. Lab instructions are paraphrased from public course assignments rather than copied verbatim. Chinese readings come from AIInfraGuide (`caomaolufei/AIInfraGuide`), which is still in progress—chapters marked "提纲" are currently outline-only. When terminology differs between AIInfraGuide and a university course, follow the course conventions in your code.

---

## 中文

# AI Infra 36 周学习计划

> 从 Linux 和 PyTorch 入门，一路做到算子、分布式训练、推理服务和集群平台。

![AI Infra](https://img.shields.io/badge/AI_Infra-111111?style=flat-square) ![License: MIT](https://img.shields.io/badge/License:_MIT-555555?style=flat-square)

[打开网页版](https://lingquan11.github.io/ai-infra-plan/)：可以勾选进度、写笔记，每个实践任务都能一键复制给 Muse，让它带你一步步做。

## 课程简介

36 周分 5 章（另有一个可选的 2 周）。每周四步：先读 AIInfraGuide 的中文文章建立直觉，再看课程补深度，然后在同一个模型上动手实践，周末用自测题检查。每章由讲义（`lecture/`）、动手实践（`lab/`）和成果展示（`showcase/`）三部分组成。

[章节总览](#章节总览) · [学习路径](#学习路径) · [学习地图](#学习地图时长与难度) · [成果展示](#成果展示) · [如何开始](#如何开始)

## 章节总览

| 章节 | 周次 | 主题 | 你将学到 | 你的收获 |
|---|---|---|---|---|
| [第 1 章 预备段](01-prep/) | 1–8 | Linux、PyTorch、Transformer 入门 | Linux 与远程开发、自动微分与 PyTorch、从 bigram 到 GPT、BPE tokenizer | 字符级 GPT、自己写的 BPE、第一批性能日志 |
| [第 2 章 训练主线](02-train/) | 9–21 | CS336 作业 1、2：一个模型从手写到分布式 | 从零实现并训练 Transformer LM，profiling 与 roofline，CUDA / Triton / FlashAttention-2，DDP、FSDP、张量并行与流水线并行 | 完整的 Transformer LM、自写 FlashAttention、手写 DDP、1 → N 卡扩展效率曲线 |
| [第 3 章 推理与服务](03-infer/) | 22–29 | 11-868 课件 + 给自己的模型写推理引擎 | KV cache 与 prefill / decode、continuous batching、PagedAttention、量化、投机解码、推理服务与压测 | 带 KV cache、continuous batching 和分页 KV cache 的推理引擎，压测报告 |
| [第 4 章 集群与平台](04-cluster/) | 30–34 | ZOMI AIInfra：通信、存储、调度、监控 | 集群网络与集合通信、checkpoint 存储、容器与 Kubernetes、GPU 调度、监控与故障恢复 | 运行在 K8s 上的推理服务、可调度的训练与推理、全链路平台 |
| [第 5 章 毕业项目](05-capstone/) | 35–36 | 技术报告 + 第一个开源 PR | 把性能日志整理成技术报告，选定方向并提交第一个开源 PR | 技术报告、第一个开源 PR |

## 学习路径

1. **[预备段](01-prep/)**（第 1–8 周）：Linux、PyTorch、Transformer 入门
   - 出口检查：第 8 周，见[第 1 章](./01-prep/)的「本章收获」
   - 过渡问题：这些优化你已经会用了，可它们内部是怎么工作的？主线会逐个拆开。
2. **[训练主线](02-train/)**（第 9–21 周）：CS336 作业 1、2：一个模型从手写到分布式
   - 过渡问题：为什么推理时 decode 阶段的瓶颈和训练完全不同？
3. **[推理与服务](03-infer/)**（第 22–29 周）：11-868 课件 + 给自己的模型写推理引擎
   - 过渡问题：训练任务和多个推理服务要共用一个集群时，资源该怎么分？
4. **[集群与平台](04-cluster/)**（第 30–34 周）：ZOMI AIInfra：通信、存储、调度、监控
5. **[毕业项目](05-capstone/)**（第 35–36 周）：技术报告 + 第一个开源 PR

## 学习地图：时长与难度

| 章节 | 周数 | 预计时长 | 难度 | 前置 | 需要 GPU 的周 | 与后续章节的关系 |
|---|---|---|---|---|---|---|
| 第 1 章 | 8 | 88–108h | ★☆☆ | 会用命令行，能读懂 Python | 第 8 周 | 第 8 周的出口检查通过后进入第 2 章 |
| 第 2 章 | 13 | 142–177h（可选周另计，缓冲周按需） | ★★★ | 第 1 章出口检查 | 第 13–14、18–20 周 | 本章训练的模型，就是第 3 章推理引擎的对象 |
| 第 3 章 | 8 | 82–102h（缓冲周按需） | ★★★ | 第 2 章 | — | 本章的推理服务在第 4 章部署到集群上 |
| 第 4 章 | 5 | 54–66h | ★★☆ | 第 2、3 章 | 第 30、32–33 周 | 第 2–4 章的性能日志汇成第 5 章的技术报告 |
| 第 5 章 | 2 | 20–30h | ★★☆ | 第 1–4 章 | — | — |

> 时长按每周计划用时加总，合计约 386–483 小时；缓冲周（按需）和可选周不计入。每周的硬件需求写在任务文件开头。

## 成果展示

已产出 0 / 37 周。

```
第 1 章 预备段　　  ░░░░░░░░░░  0/8
第 2 章 训练主线　  ░░░░░░░░░░  0/14
第 3 章 推理与服务  ░░░░░░░░░░  0/8
第 4 章 集群与平台  ░░░░░░░░░░  0/5
第 5 章 毕业项目　  ░░░░░░░░░░  0/2
```

还没有成果。每完成一周，在对应章节的 `showcase/` 下建一个目录，格式见[第 1 章成果展示](01-prep/showcase/README.md)。

## 如何开始

1. 打开[网页版](https://lingquan11.github.io/ai-infra-plan/)从第 1 周开始，或者在仓库里读[第 1 章](01-prep/)
2. 每周四步：读本章 `lecture/` 里的中文阅读 → 看课程 → 做 `lab/` 里的任务（可以在网页上点「复制给 Muse」让它带你做）→ 周末用自测题检查
3. 第 2 周建好主线仓库，之后的代码都放在那里
4. 每完成一周，把成果放进该章的 `showcase/`，然后运行 `python scripts/build_docs.py`

## 先修要求

- 一台能联网的电脑；Windows 用 WSL2 + Ubuntu（第 1 周会装好）
- 能读写基本的 Python
- 第 8 周开始需要按小时租用云 GPU，每周的硬件需求写在任务文件开头

## 维护

- 改路线只改 `plan.json`（网页也读它），然后运行 `python scripts/build_docs.py` 重新生成全部文档；CI 会运行 `--check`，忘了重新生成会报错
- 手写的只有各章 `showcase/` 下的成果目录和 `lecture/notes/` 里的笔记

## 目录结构

```text
ai-infra-plan/
├── README.md               # 课程首页（生成）
├── index.html              # 网页版：勾选进度、写笔记、复制给 Muse
├── plan.json               # 学习路线的唯一数据源
├── 01-prep/ … 05-capstone/ # 一章一个目录
│   ├── README.md           # 章节导读（生成）
│   ├── lecture/README.md   # 逐周的中文阅读和课程（生成）
│   ├── lab/                # 每周一个任务文件（生成）
│   └── showcase/           # 成果展示：README 总表（生成）+ 每周一个成果目录（手写）
└── scripts/build_docs.py   # 从 plan.json 和 showcase/ 生成以上文档
```

> 课程信息按 2025–2026 学年的版本整理，2026 年 11 月核对过链接；各课程每年改版，以官网为准。实践任务的说明是按课程作业要求改写的等效描述，不是原作业文本。中文阅读来自 AIInfraGuide（caomaolufei/AIInfraGuide），它还在持续更新，标着「提纲」的章节暂时只有大纲；术语或写法与课程不一致时，写代码以课程为准。
