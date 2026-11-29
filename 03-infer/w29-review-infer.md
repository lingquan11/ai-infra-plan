<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 29 周：缓冲周：第二段复盘

> 课程：补完 + 复盘 ｜ 预计用时：按需
> 本周产出：第二段报告

## 先读

**中文阅读（AIInfraGuide）**

- [推理并行策略总览](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第6章-分布式推理/61-推理并行策略总览/)
- [张量并行推理](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第6章-分布式推理/62-张量并行推理/)

## 任务一：第二段复盘报告

**目标**：把推理部分的工作整理成报告。

**步骤**

1. 补完没做完的任务
2. 整理推理部分的 perf-log，画出关键指标的变化
3. 写 notes/segment2-report.md

**验收**

- ✅ 报告完成
- ✅ 打 git tag v2-inference

## 自测（周末）

1. 给定 70B 稠密模型和一台 8 卡 H100，说清 TP=8 与 TP=4 + DP=2 在单请求延迟、总吞吐和 KV cache 容量上的差别

## 本章收尾

本周做完后，读一下[过渡问题](README.md#下一章)，带着它进入下一章。

## 成果

完成后新建 `showcase/w29-review-infer/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 28 周](w28-vllm-pd.md) ｜ [第 3 章导读](README.md) ｜ [第 30 周 →](../04-cluster/w30-cluster-network.md)
