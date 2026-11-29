<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 8 周：预览训练优化 + 租卡实操

> 课程：Karpathy Let's reproduce GPT-2 ｜ 预计用时：12–15h ｜ 硬件：按小时租一张云 GPU
> 本周产出：第一批性能日志 + 优化清单

## 先读

**中文阅读（AIInfraGuide）**

- [数学基础](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/第2章-数学基础/) — 读数值计算与混合精度部分，对应本周打开的 BF16

**课程**

- [Karpathy：Let's reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU)
- [配套代码 build-nanogpt](https://github.com/karpathy/build-nanogpt)

## 任务一：租一张云 GPU 并跑通环境

**目标**：熟悉后面会反复用到的租卡流程。

**步骤**

1. 在任一按小时计费的云 GPU 平台租一张卡（国内外平台都可以）
2. ssh 登录，用 nvidia-smi 查看型号、显存、驱动和 CUDA 版本
3. 用 uv 安装 PyTorch，确认 torch.cuda.is_available() 为 True
4. 在 tmux 中启动训练，断开后再连回查看
5. 用完立即关机或释放实例，查看账单确认计费已停止

**验收**

- ✅ 能在 15 分钟内从零开一台机器并跑起训练
- ✅ 查到自己所用显卡的 BF16 峰值算力和显存带宽（官方规格）

## 任务二：缩小版 GPT-2 训练与优化清单

**目标**：先用一遍主流训练优化并记下效果，后面再亲手实现它们。

**步骤**

1. 跟着视频写出 GPT-2 124M 结构（显存不够就减少层数）
2. 用小数据集在单卡上训练，记录基线吞吐 tokens/s
3. 依次打开：TF32 / BF16 混合精度、torch.compile、F.scaled_dot_product_attention（FlashAttention）、词表补齐到 2 的幂、fused AdamW
4. 每打开一项，在 perf-log.md 记一行吞吐和显存
5. 在 notes/ 写一份清单：每项优化为什么能加速，以及主线第 13–19 周会在哪里亲手实现它

**验收**

- ✅ perf-log.md 中至少有 5 行对比数据
- ✅ 清单完成

## 自测（周末）

1. 说清 BF16 和 FP16 同为 16 位，为什么大模型训练更常用 BF16（指数位更宽、动态范围接近 FP32，通常不必做 loss scaling）

## 本章收尾

本周做完后，对照本章导读里的[出口检查](README.md#出口检查)逐条确认，再读一下[过渡问题](README.md#下一章)，带着它进入下一章。

## 成果

完成后新建 `showcase/w08-gpt2-preview/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 7 周](w07-bpe-tokenizer.md) ｜ [第 1 章导读](README.md) ｜ [第 9 周 →](../02-train/w09-tokenizer-estimate.md)
