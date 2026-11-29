<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# （可选 +2 周）手写深度学习框架

> 课程：CMU 11-868 作业 2 · miniTorch ｜ 预计用时：10–15h，共 2 周
> 本周产出：迷你框架

## 先读

**课程**

- [CMU 11-868 第 3 周：深度学习框架与自动微分（课件）](https://llmsystem.github.io/llmsystem2026spring/docs/Syllabus)
- [CMU 11-868 作业页](https://llmsystem.github.io/llmsystemhomework/)
- [另一个选择：CMU 10-414/714 Deep Learning Systems（Needle 框架）](https://dlsyscourse.org/) — 在线评测已关闭，只能用本地测试

## 任务一：实现一个迷你张量框架

**目标**：弄懂 PyTorch 这类框架内部怎么存张量、怎么调度运算、怎么做自动微分。

**步骤**

1. 张量存储：一维 buffer + shape + strides，实现索引，以及不复制数据的转置
2. 实现广播规则
3. 实现 map、zip、reduce 三类基础运算，在其上构建常用算子
4. 实现自动微分：记录计算历史，拓扑排序后按链式法则反向传播
5. 用自己的框架训练一个小网络，与 PyTorch 对比结果

**验收**

- ✅ 作业自带的测试通过
- ✅ 能解释 stride 如何让 transpose、view 不复制数据

## 成果

完成后新建 `showcase/w12x-minitorch/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 12 周](w12-ablation-baseline.md) ｜ [第 2 章导读](README.md) ｜ [第 13 周 →](w13-profiling-roofline.md)
