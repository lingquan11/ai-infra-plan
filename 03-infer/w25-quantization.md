<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 25 周：权重量化

> 课程：11-868 第 11–12 周 ｜ 预计用时：12–15h
> 本周产出：量化推理

## 先读

**中文阅读（AIInfraGuide）**

- [量化基础](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第4章-量化/41-量化基础/)
- [W8A8 与 SmoothQuant](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第4章-量化/42-w8a8与smoothquant/)
- [Weight-only INT4](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第4章-量化/43-weight-only-int4/) — 对应本周的 INT4 打包与分组量化
- [KV Cache 量化](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第4章-量化/44-kv-cache量化/)
- [（选读）FP8 与 NVFP4/MXFP4](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第4章-量化/45-fp8与nvfp4-mxfp4/)

**课程**

- [CMU 11-868 第 11–12 周：量化 I、II（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)
- [论文：GPTQ](https://arxiv.org/abs/2210.17323)
- [论文：AWQ](https://arxiv.org/abs/2306.00978)
- [ZOMI AIInfra 05 大模型推理（量化章节）](https://infrasys-ai.github.io/aiinfra-docs/) — 中文

## 任务一：INT8 / INT4 权重量化推理

**目标**：用更少的字节读权重，直接缓解 decode 的访存瓶颈。

**步骤**

1. 实现按通道的对称 INT8 权重量化与反量化
2. 写一个 Triton kernel：读取 INT8 权重，在寄存器中反量化后做矩阵乘，激活保持 BF16
3. 扩展到 INT4：两个值打包进一个字节，按组量化（组大小 128）
4. 测量验证集 loss、decode 速度和显存
5. （选读）弄懂 GPTQ、AWQ 为什么比直接四舍五入更准

**验收**

- ✅ 一张精度 / 速度 / 显存对比表

**提示**：第 14–15 周写 GEMM 和 Triton 的经验在这里直接复用。

## 自测（周末）

1. 判断 70B 模型只有 2 张 A100 80GB 时该选 FP16、W8A8 还是 INT4 weight-only，并说明 A100 为什么用不了 FP8
2. 解释为什么小 batch decode 时 INT4 weight-only 往往更快，而大 batch 时 W8A8 可能反超

## 成果

完成后新建 `showcase/w25-quantization/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 24 周](w24-paged-attention.md) ｜ [第 3 章导读](README.md) ｜ [第 26 周 →](w26-speculative-decoding.md)
