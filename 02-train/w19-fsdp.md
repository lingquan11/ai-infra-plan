<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 19 周：优化器分片、FSDP 与并行策略

> 课程：CS336 第 8 讲 · 作业 2 §6–8 ｜ 预计用时：12–15h ｜ 硬件：2–4 张卡
> 本周产出：分片训练 + 并行策略分析

## 先读

**中文阅读（AIInfraGuide）**

- [PyTorch 数据并行从原理到实战](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/42-pytorch-数据并行从原理到实战/)
- [第 5 章 ZeRO 系列](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/第5章-zero系列/) — 目前还是提纲，作者写完后再补读；这周先以课程为准

**课程**

- [CS336 第 8 讲：并行（下）](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)
- [Ultra-Scale Playbook：ZeRO 部分](https://huggingface.co/spaces/nanotron/ultrascale-playbook)
- [论文：ZeRO](https://arxiv.org/abs/1910.02054)

## 任务一：[作业 2 §6] 优化器状态分片

**目标**：实现 ZeRO-1，体会分片如何省显存。

**步骤**

1. 每个 rank 只为自己负责的那部分参数保存 AdamW 状态并执行更新
2. 更新后把参数同步给其他 rank
3. 测量每张卡的显存下降比例，与理论值比较

**验收**

- ✅ 训练结果与 DDP 一致
- ✅ 显存对比数据

## 任务二：[作业 2 §7–8] FSDP 与并行策略分析

**目标**：理解全分片的代价，并能为给定场景选择并行方案。

**步骤**

1. 实现或使用 FSDP：参数、梯度、优化器状态全部分片
2. 弄清前向前 all-gather 参数、反向后 reduce-scatter 梯度的流程，以及它和 ZeRO-3 的对应关系
3. 为数据并行、FSDP、张量并行、FSDP + 张量并行分别写出每一步的通信量公式
4. 判断在不同模型规模、卡数和带宽下哪种方案更优

**验收**

- ✅ 显存和吞吐对比
- ✅ 一份书面的并行策略分析

## 自测（周末）

1. 一句话讲清 ZeRO-2 和 ZeRO-3 的区别：哪些状态被切分、每步通信量分别约为 DDP 的几倍、每卡显存降到多少

## 成果

完成后新建 `showcase/w19-fsdp/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 18 周](w18-collectives-ddp.md) ｜ [第 2 章导读](README.md) ｜ [第 20 周 →](w20-tp-pp.md)
