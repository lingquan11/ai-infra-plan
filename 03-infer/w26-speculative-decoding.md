<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 26 周：投机解码

> 课程：11-868 第 5 周 ｜ 预计用时：10–12h
> 本周产出：投机解码 + 加速比

## 先读

**中文阅读（AIInfraGuide）**

- [投机解码核心原理](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第5章-speculative-decoding/51-投机解码核心原理/)
- [Draft 模型与无模型方案](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第5章-speculative-decoding/52-draft模型与无模型方案/)
- [Medusa、EAGLE 与 MTP](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第5章-speculative-decoding/53-medusa与eagle/)
- [收益边界与限制](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第5章-speculative-decoding/54-收益边界与限制/)

**课程**

- [CMU 11-868 第 5 周：生成与投机解码（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)
- [论文：Fast Inference from Transformers via Speculative Decoding](https://arxiv.org/abs/2211.17192)

## 任务一：用自己训的小模型做投机解码

**目标**：用小模型猜、大模型并行验证，降低延迟。

**步骤**

1. 用第 11 周的训练代码训一个更小的 draft 模型（同一个 tokenizer、同一份数据）
2. 实现投机解码：draft 模型连续猜 k 个 token，目标模型一次前向并行验证，按接受-拒绝采样规则决定保留几个
3. 验证正确性：温度为 0 时，输出与只用目标模型完全相同
4. 测量接受率和加速比随 k 的变化

**验收**

- ✅ 温度为 0 时输出一致
- ✅ 一条 k 与加速比的曲线

## 自测（周末）

1. 说清投机解码为什么不改变目标模型的输出分布（拒绝采样的修正机制）
2. 列出至少 3 种投机解码不划算的情况，比如高温度采样、batch 已经很大、draft 模型太弱导致接受率过低

## 成果

完成后新建 `showcase/w26-speculative-decoding/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 25 周](w25-quantization.md) ｜ [第 3 章导读](README.md) ｜ [第 27 周 →](w27-serving-benchmark.md)
