<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 21 周：缓冲周：第一段复盘

> 课程：补完 + 复盘 ｜ 预计用时：按需
> 本周产出：第一段报告

## 先读

**中文阅读（AIInfraGuide）**

- [AI Infra 学习路线](https://caomaolufei.github.io/AIInfraGuide/guides/ai-infra学习路线/) — 读「新人破局指南」和「核心思维模型」，对照自己的复盘
- [第 8 章 混合精度与显存优化](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/第8章-混合精度与显存优化/) — 目前还是提纲，作者写完后再补读；这周先以课程为准

## 任务一：第一段复盘报告

**目标**：把 13 周的工作沉淀成一份可以展示的报告。

**步骤**

1. 补完没做完的任务
2. 根据 perf-log 画出从 v0-baseline 到现在的吞吐、显存、MFU 变化
3. 每项优化写一句它为什么有效
4. 写下你预期推理阶段会遇到哪些不同的瓶颈

**验收**

- ✅ notes/segment1-report.md 完成
- ✅ 打 git tag v1-training

## 本章收尾

本周做完后，读一下[过渡问题](README.md#下一章)，带着它进入下一章。

## 成果

完成后新建 `showcase/w21-review-train/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 20 周](w20-tp-pp.md) ｜ [第 2 章导读](README.md) ｜ [第 22 周 →](../03-infer/w22-kv-cache.md)
