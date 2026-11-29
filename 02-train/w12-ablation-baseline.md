<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 12 周：实验与消融，冻结基线

> 课程：CS336 作业 1 ｜ 预计用时：10–12h
> 本周产出：tag v0-baseline

## 先读

**中文阅读（AIInfraGuide）**

- [AI Infra 学习路线](https://caomaolufei.github.io/AIInfraGuide/guides/ai-infra学习路线/) — 读「第一层：CUDA 编程与算子优化」，预习下一阶段

**课程**

- [CS336 作业 1 handout 的实验部分](https://github.com/stanford-cs336/assignment1-basics)

## 任务一：[作业 1] 实验与消融

**目标**：学会用实验回答「这个设计为什么存在」。

**步骤**

1. 学习率扫描：找到最佳值和开始发散的边界
2. 改变 batch size，观察对效果和吞吐的影响
3. 消融：去掉 RMSNorm、改成 post-norm、去掉 RoPE、把 SwiGLU 换成参数量相当的 SiLU 前馈
4. 在 OpenWebText 子集上训练，与 TinyStories 对比
5. 每个实验画 loss 曲线并写一句结论

**验收**

- ✅ 每个实验都有曲线和结论
- ✅ 打 git tag v0-baseline，作为整个计划的基线

## 成果

完成后新建 `showcase/w12-ablation-baseline/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 11 周](w11-training-baseline.md) ｜ [第 2 章导读](README.md) ｜ [可选周 →](w12x-minitorch.md)
