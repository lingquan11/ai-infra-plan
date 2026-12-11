<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->

[English](#english) | [中文](#中文)

## English

# AI Infra 36-Week Study Plan

> From Linux and PyTorch basics all the way to kernels, distributed training, inference serving, and cluster platforms.

![AI Infra](https://img.shields.io/badge/AI_Infra-111111?style=flat-square) ![License: MIT](https://img.shields.io/badge/License:_MIT-555555?style=flat-square)

[Open the web version](https://lingquan11.github.io/ai-infra-plan/): track your progress with checkboxes, take notes, and copy each lab task to Muse in one click so it can walk you through it step by step.

## About

The 36 weeks are split into 5 chapters (plus one optional 2-week detour). Each week follows four steps: read the Chinese AIInfraGuide articles first to build intuition, study the course material for depth, get hands-on with the same model, then check yourself with the weekend quiz. Each chapter has three parts: lectures (`lecture/`), labs (`lab/`), and a showcase (`showcase/`).

[Chapter Overview](#chapter-overview) · [Learning Path](#learning-path) · [Learning Map](#learning-map-time-and-difficulty) · [Showcase](#showcase) · [Getting Started](#getting-started)

## Chapter Overview

| Chapter | Weeks | Theme | What You Will Learn | What You Will Have |
|---|---|---|---|---|
| [Chapter 1 Foundations](01-prep/) | 1–8 | Getting started with Linux, PyTorch, and Transformers | Linux and remote development, automatic differentiation and PyTorch, from bigram to GPT, BPE tokenizer | A character-level GPT, a hand-written BPE tokenizer, your first performance logs |
| [Chapter 2 Training Track](02-train/) | 9–21 | CS336 Assignments 1 & 2: one model, from hand-written to distributed | Implement and train a Transformer LM from scratch, profiling and the roofline model, CUDA / Triton / FlashAttention-2, DDP, FSDP, tensor parallelism and pipeline parallelism | A complete Transformer LM, hand-written FlashAttention, hand-written DDP, 1 → N GPU scaling-efficiency curves |
| [Chapter 3 Inference & Serving](03-infer/) | 22–29 | 11-868 lectures + writing an inference engine for your own model | KV cache and prefill / decode, continuous batching, PagedAttention, quantization, speculative decoding, inference serving and load testing | An inference engine with KV cache, continuous batching and a paged KV cache, plus a load-test report |
| [Chapter 4 Clusters & Platforms](04-cluster/) | 30–34 | ZOMI AIInfra: communication, storage, scheduling, monitoring | Cluster networking and collective communication, checkpoint storage, containers and Kubernetes, GPU scheduling, monitoring and failure recovery | An inference service running on K8s, schedulable training and inference, an end-to-end platform |
| [Chapter 5 Capstone](05-capstone/) | 35–36 | Technical report + first open-source PR | Turn your performance logs into a technical report, pick a direction, and submit your first open-source PR | A technical report, your first open-source PR |

## Learning Path

1. **[Foundations](01-prep/)** (Weeks 1–8): Getting started with Linux, PyTorch, and Transformers
   - Exit check: Week 8, see “What this chapter leaves you with” in [Chapter 1](./01-prep/)
   - Bridge question: You can already use these optimizations — but how do they work inside? The main track takes them apart one by one.
2. **[Training Track](02-train/)** (Weeks 9–21): CS336 Assignments 1 & 2: one model, from hand-written to distributed
   - Bridge question: Why is the decode-stage bottleneck in inference completely different from training?
3. **[Inference & Serving](03-infer/)** (Weeks 22–29): 11-868 lectures + writing an inference engine for your own model
   - Bridge question: When training jobs and multiple inference services share one cluster, how should the resources be divided?
4. **[Clusters & Platforms](04-cluster/)** (Weeks 30–34): ZOMI AIInfra: communication, storage, scheduling, monitoring
5. **[Capstone](05-capstone/)** (Weeks 35–36): Technical report + first open-source PR

## Learning Map: Time and Difficulty

| Chapter | Weeks | Estimated Time | Difficulty | Prerequisites | Weeks Needing a GPU | Relation to Later Chapters |
|---|---|---|---|---|---|---|
| Chapter 1 | 8 | 88–108h | ★☆☆ | Comfortable with the command line; can read Python | Weeks 8 | Pass the Week 8 exit check to enter Chapter 2 |
| Chapter 2 | 13 | 142–177h (optional weeks counted separately, buffer weeks as needed) | ★★★ | Chapter 1 exit check | Weeks 13–14, 18–20 | The model trained in this chapter is the target of the Chapter 3 inference engine |
| Chapter 3 | 8 | 82–102h (buffer weeks as needed) | ★★★ | Chapter 2 | — | The inference service from this chapter is deployed onto a cluster in Chapter 4 |
| Chapter 4 | 5 | 54–66h | ★★☆ | Chapters 2 and 3 | Weeks 30, 32–33 | The performance logs from Chapters 2–4 come together as the Chapter 5 technical report |
| Chapter 5 | 2 | 20–30h | ★★☆ | Chapters 1–4 | — | — |

> Total time is the sum of the planned weekly hours, roughly 386–483 hours in total; buffer weeks (as needed) and optional weeks are not counted. Each week's hardware requirements are listed at the top of its task file.

## Showcase

Completed 0 / 37 weeks.

```
Chapter 1 Foundations           ░░░░░░░░░░  0/8
Chapter 2 Training Track        ░░░░░░░░░░  0/14
Chapter 3 Inference & Serving   ░░░░░░░░░░  0/8
Chapter 4 Clusters & Platforms  ░░░░░░░░░░  0/5
Chapter 5 Capstone              ░░░░░░░░░░  0/2
```

No results yet. After finishing a week, create a directory for it under that chapter's `showcase/`; see the format in the [Chapter 1 showcase](01-prep/showcase/README.md).

## Getting Started

1. Open the [web version](https://lingquan11.github.io/ai-infra-plan/) and start from Week 1, or read [Chapter 1](01-prep/) in the repo
2. Four steps every week: read the Chinese readings in the chapter's `lecture/` → study the course material → do the tasks in `lab/` (on the web version, click “Copy to Muse” and let it guide you) → check yourself with the weekend quiz
3. Set up your main-track repo in Week 2; all later code lives there
4. After each week, put your results in that chapter's `showcase/`, then run `python scripts/build_docs.py`

## Prerequisites

- A computer with internet access; on Windows use WSL2 + Ubuntu (set up in Week 1)
- Can read and write basic Python
- From Week 8 on you will rent cloud GPUs by the hour; each week's hardware needs are listed at the top of its task file

## Maintenance

- To change the route, edit only `plan.json` (the web version reads it too), then run `python scripts/build_docs.py` to regenerate all docs; CI runs `--check`, so forgetting to regenerate fails the build
- The only hand-written parts are the result directories under each chapter's `showcase/` and the notes in `lecture/notes/`

## Repository Layout

```text
ai-infra-plan/
├── README.md               # Course home page (generated)
├── index.html              # Web version: progress checkboxes, notes, copy to Muse
├── plan.json               # The single source of truth for the study route
├── 01-prep/ … 05-capstone/ # One directory per chapter
│   ├── README.md           # Chapter guide (generated)
│   ├── lecture/README.md   # Weekly Chinese readings and courses (generated)
│   ├── lab/                # One task file per week (generated)
│   └── showcase/           # Showcase: index README (generated) + one result directory per week (hand-written)
└── scripts/build_docs.py   # Generates the docs above from plan.json and showcase/
```

> Course information follows the 2025–2026 academic-year versions, with links checked in November 2026; courses change every year, so the official sites prevail. Lab instructions are equivalent descriptions rewritten from course assignment requirements, not the original assignment text. The Chinese readings come from AIInfraGuide (caomaolufei/AIInfraGuide), which is still being updated; chapters marked as outlines have only an outline for now. If terminology or wording differs from the course, follow the course when writing code.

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
