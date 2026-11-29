<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 4 章：集群与平台

> ZOMI AIInfra：通信、存储、调度、监控
>
> 第 30–34 周 ｜ 约 54–66h ｜ 难度 ★★☆ ｜ 前置：第 2、3 章 ｜ 已产出 0 / 5 周

一周一个文件，从上到下做：先读、任务（逐条对照 ✅ 验收）、周末自测。[网页版](https://lingquan11.github.io/ai-infra-plan/)里可以勾选进度，把任务一键复制给 Muse。

| 周 | 主题 | 课程 | 用时 | 硬件 | 本周产出 |
|---|---|---|---|---|---|
| [30](w30-cluster-network.md) | AI 集群与网络通信 | ZOMI AIInfra 01–02 | 10–12h | 短期租一台多卡机器 | 通信实测报告 |
| [31](w31-checkpoint-storage.md) | 集合通信与 checkpoint 存储 | ZOMI AIInfra 02 | 10–12h | — | checkpoint 开销分析 |
| [32](w32-k8s-basics.md) | 容器与 Kubernetes 基础 | ZOMI AIInfra 03 | 10–12h | 本地 kind 集群即可，不需要 GPU | 运行在 K8s 上的推理服务 |
| [33](w33-gpu-scheduling.md) | GPU 调度与分布式训练任务 | ZOMI AIInfra 03 | 12–15h | kind 上可以不用 GPU 练调度；验证 GPU 调度需要短期租一个带 GPU 的云 K8s | 可调度的训练与推理 |
| [34](w34-monitoring.md) | 监控、故障恢复与全链路 | ZOMI AIInfra 03 | 12–15h | — | 全链路平台 |

## 下一章

第 2–4 章的性能日志汇成第 5 章的技术报告。

→ [第 5 章 毕业项目](../05-capstone/)：技术报告 + 第一个开源 PR
