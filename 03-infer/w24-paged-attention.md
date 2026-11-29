<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 24 周：PagedAttention：分页管理 KV cache

> 课程：vLLM 论文 · 11-868 第 14 周 ｜ 预计用时：12–15h
> 本周产出：分页 KV cache

## 先读

**中文阅读（AIInfraGuide）**

- [PagedAttention](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第2章-推理引擎核心技术/21-pagedattention/)
- [nano-vllm：KV Cache 与 BlockManager](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/34-kvcache与blockmanager/)
- [nano-vllm：模型骨架与核心算子](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/33-模型与核心算子/)

**课程**

- [论文：vLLM / PagedAttention](https://arxiv.org/abs/2309.06180)
- [CMU 11-868 第 14 周：PagedAttention 与 vLLM（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)

## 任务一：block 管理器与分页注意力

**目标**：解决 KV cache 的碎片问题，提高并发数。

**步骤**

1. 先观察：按最大长度连续预分配 KV cache 会浪费多少显存
2. 实现 block 管理器：把 KV cache 切成固定大小的块（如 16 个 token），每个请求维护一张逻辑块到物理块的块表
3. 实现分配、释放，以及显存不足时的抢占（重算或换出）
4. 修改注意力，按块表读取 K、V（先用 PyTorch 索引实现，选做 Triton kernel）
5. 测量同样显存下可以同时服务的请求数

**验收**

- ✅ 输出与不分页的版本一致
- ✅ 最大并发数的前后对比

## 自测（周末）

1. 画出 KV cache 管理全链路：分配、碎片化、PagedAttention 的逻辑块到物理块映射、前缀缓存如何靠哈希复用已有的块

## 成果

完成后新建 `showcase/w24-paged-attention/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 23 周](w23-continuous-batching.md) ｜ [第 3 章导读](README.md) ｜ [第 25 周 →](w25-quantization.md)
