<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 27 周：推理服务化与压测

> 课程：SGLang · 11-868 第 13 周 ｜ 预计用时：12–15h
> 本周产出：OpenAI 兼容服务 + 压测报告

## 先读

**中文阅读（AIInfraGuide）**

- [Prefix Cache 与 RadixAttention](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第2章-推理引擎核心技术/23-prefix-cache-与-radixattention/)
- [Chunked Prefill 与统一调度](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第2章-推理引擎核心技术/24-chunked-prefill-与统一调度/)
- [nano-vllm：ModelRunner、CUDA Graph 与性能基准](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第3章-nano-vllm源码解读/36-modelrunner引擎循环与性能/)

**课程**

- [论文：SGLang（RadixAttention 前缀缓存）](https://arxiv.org/abs/2312.07104)
- [CMU 11-868 第 13 周：LLM serving with SGLang（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)

## 任务一：OpenAI 兼容服务 + 压测

**目标**：把引擎变成能被真实流量调用的服务，并用指标衡量它。

**步骤**

1. 用 FastAPI 实现兼容 OpenAI 的 /v1/completions 和 /v1/chat/completions，支持流式输出（SSE）
2. 引擎在独立循环中运行，请求通过异步队列进出
3. 前缀缓存：对 prompt 前缀对应的 KV 块做哈希复用
4. chunked prefill：把长 prompt 分块，与 decode 混合调度
5. 写压测脚本：按泊松到达率发送请求，统计 TTFT、TPOT、吞吐和 P50 / P99
6. 画出 QPS-延迟曲线

**验收**

- ✅ 能用 OpenAI 官方 SDK 调用你的服务
- ✅ 一份压测报告

## 自测（周末）

1. 你的压测报告至少包含 QPS、TTFT（P50/P95）、TPOT（P50/P95）、吞吐、显存峰值、GPU 利用率；所有压测配置写在一个文件里，两次测试之间只改一个变量

## 成果

完成后新建 `showcase/w27-serving-benchmark/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 26 周](w26-speculative-decoding.md) ｜ [第 3 章导读](README.md) ｜ [第 28 周 →](w28-vllm-pd.md)
