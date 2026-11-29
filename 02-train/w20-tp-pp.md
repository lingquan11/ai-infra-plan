<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 20 周：张量并行与流水线并行

> 课程：picotron · Playbook · 11-868 第 10 周 ｜ 预计用时：12–15h ｜ 硬件：2–4 张卡
> 本周产出：1 → N 卡扩展效率曲线

## 先读

**中文阅读（AIInfraGuide）**

- [第 6 章 张量并行与序列并行](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/第6章-张量并行与序列并行/) — 目前还是提纲，作者写完后再补读；这周先以课程为准
- [第 7 章 流水线并行](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/第7章-流水线并行/) — 目前还是提纲，作者写完后再补读；这周先以课程为准
- [第 11 章 3D 并行与混合并行策略](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/第11章-3d并行与混合并行策略/) — 目前还是提纲，作者写完后再补读；这周先以课程为准

**课程**

- [Ultra-Scale Playbook：张量并行与流水线并行部分](https://huggingface.co/spaces/nanotron/ultrascale-playbook)
- [CMU 11-868 第 10 周：GPipe、Megatron-LM（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)
- [picotron（最小的 4D 并行训练框架）](https://github.com/huggingface/picotron)
- [picotron 逐步教程视频](https://www.youtube.com/playlist?list=PL-_armZiJvAnhcRr6yTJ0__f3Oi-LLi9S)
- [ZOMI AIInfra 04 大模型训练（并行章节）](https://github.com/Infrasys-AI/AIInfra) — 中文，配 B 站视频

## 任务一：Megatron 式张量并行

**目标**：在层内切分模型，并把通信降到每个块一次。

**步骤**

1. MLP：第一层按列切，第二层按行切，只在块末尾做一次 all-reduce
2. 注意力：按 head 切分 Q、K、V，输出投影按行切
3. 与单卡输出比对
4. 测量 2 卡、4 卡下的吞吐和通信占比

**验收**

- ✅ 输出与单卡一致

## 任务二：流水线并行

**目标**：实现 1F1B 调度并量化 bubble。

**步骤**

1. 把模型层切成 2–4 段放到不同 rank，用 send / recv 传递激活和梯度
2. 先实现 GPipe：所有 micro-batch 先做完前向，再做反向
3. 再实现 1F1B 调度
4. 计算并实测 bubble 比例随 micro-batch 数量的变化
5. 画出 1 → N 卡的扩展效率曲线

**验收**

- ✅ 扩展效率曲线 + bubble 分析

## 自测（周末）

1. 为 64 卡集群（8 节点 × 8 卡）设计 TP=8（机内）、PP=4（跨机）、DP=2 的方案，标出哪些通信走 NVLink、哪些走 IB，解释张量并行为什么不跨机

## 成果

完成后新建 `showcase/w20-tp-pp/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 19 周](w19-fsdp.md) ｜ [第 2 章导读](README.md) ｜ [第 21 周 →](w21-review-train.md)
