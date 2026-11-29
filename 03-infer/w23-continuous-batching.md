<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 23 周：从静态 batching 到 continuous batching

> 课程：Orca · 11-868 第 13 周 ｜ 预计用时：12–15h
> 本周产出：continuous batching 调度器

## 先读

**中文阅读（AIInfraGuide）**

- [Continuous Batching](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第2章-推理引擎核心技术/22-continuous-batching/)
- [nano-vllm：项目全景与四层架构](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/31-项目全景与四层架构/)
- [nano-vllm：配置、入口与一次 generate 的全流程](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/32-配置入口与推理主循环/)
- [nano-vllm：Scheduler 与连续批处理](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/35-scheduler与连续批处理/)

**课程**

- [论文：Orca（迭代级调度）](https://www.usenix.org/conference/osdi22/presentation/yu)
- [CMU 11-868 第 13 周：LLM serving（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)
- [nano-vllm（约千行的 vLLM 最小实现，作参考）](https://github.com/GeeeekExplorer/nano-vllm)

## 任务一：continuous batching 调度器

**目标**：让 GPU 不再等最慢的那个请求。

**步骤**

1. 读 nano-vllm 的整体结构（引擎、调度器、模型执行、采样）作参考，但给自己的模型实现
2. 静态 batching：一批请求左填充后一起生成，测量短请求等待长请求造成的浪费
3. continuous batching：每个 decode 步结束后移出已完成的请求，从等待队列补入新请求
4. 用一组长度随机的请求，对比逐条生成、静态 batching、continuous batching 的吞吐

**验收**

- ✅ 三种方式的吞吐对比表
- ✅ 能解释迭代级调度为什么能提高 GPU 利用率

## 自测（周末）

1. 向不懂技术的人讲清 static batching 和 continuous batching 的区别，以及后者为什么能大幅提高 GPU 利用率

## 成果

完成后新建 `showcase/w23-continuous-batching/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 22 周](w22-kv-cache.md) ｜ [第 3 章导读](README.md) ｜ [第 24 周 →](w24-paged-attention.md)
