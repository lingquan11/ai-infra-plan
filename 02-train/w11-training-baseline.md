<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 11 周：训练基础设施 + 性能基线

> 课程：CS336 第 4 讲（选看）· 作业 1 ｜ 预计用时：12–15h
> 本周产出：会讲故事的小模型 + 主线性能基线

## 先读

**中文阅读（AIInfraGuide）**

- [从 Transformer 到 LLM 自回归生成深入理解](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/38-从transformer到llm自回归生成深入理解/) — 对应本周的解码与采样
- [优化器：从 SGD 到 AdamW 与显存开销分析](https://caomaolufei.github.io/AIInfraGuide/distributed/模块三-分布式训练/31-优化器原理与显存开销分析/) — 对应本周手写 AdamW

**课程**

- [CS336 第 4 讲：注意力变体与 MoE（选看）](https://www.youtube.com/playlist?list=PLoROMvodv4rMqXOcazWaTUHhq-yembLCV)

## 任务一：[作业 1] 训练所需的全部部件

**目标**：写出一个完整、可复现的训练脚本。

**步骤**

1. 数值稳定的交叉熵
2. 手写 AdamW：一阶、二阶矩，偏差修正，解耦权重衰减
3. 带 warmup 的余弦学习率调度
4. 按全局 L2 范数做梯度裁剪
5. 数据加载：用 np.memmap 打开 tokenize 好的大数组，随机采样 batch
6. checkpoint：保存和恢复模型、优化器和迭代步数
7. 训练脚本：命令行配置超参，定期评估验证集 loss，记录日志
8. 解码：带温度和 top-p 的采样生成

**验收**

- ✅ 相关测试通过
- ✅ 在 TinyStories 上训出能写通顺小故事的模型

## 任务二：建立主线性能基线

**目标**：之后的每项优化都和这条基线比较。

**步骤**

1. 记录训练吞吐 tokens/s 和峰值显存（torch.cuda.max_memory_allocated）
2. 用第 9 周的公式算出每步 FLOPs，除以每步耗时，得到实际 FLOP/s
3. 再除以 GPU 的 BF16 理论峰值，得到 MFU
4. 把手算的显存和实测对比，解释差异

**验收**

- ✅ perf-log.md 写入主线第一条记录
- ✅ 手算与实测相差在 20% 以内

## 自测（周末）

1. 口算 7B 模型用 Adam 训练的显存：FP16 参数约 14GB，FP32 参数副本加一阶、二阶动量约 84GB，判断单张 80GB 显卡能不能放下

## 成果

完成后新建 `showcase/w11-training-baseline/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 10 周](w10-transformer-lm.md) ｜ [第 2 章导读](README.md) ｜ [第 12 周 →](w12-ablation-baseline.md)
