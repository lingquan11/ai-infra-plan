<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 4 周：语言模型入门：bigram 与 MLP

> 课程：Karpathy makemore 第 1–2 集 ｜ 预计用时：10–12h
> 本周产出：能生成名字的 MLP 语言模型

## 先读

**中文阅读（AIInfraGuide）**

- [AI Infra 工程师为什么必须懂 Transformer](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/31-ai-infra工程师为什么必须懂transformer/)
- [数学基础](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/第2章-数学基础/) — 读线性代数与矩阵维度部分

**课程**

- [Karpathy：building makemore（bigram 语言模型）](https://youtu.be/PaCmpygFfXo)
- [Karpathy：makemore Part 2: MLP](https://youtu.be/TCH_1BHY58I)
- [3Blue1Brown 神经网络系列（前 4 章）](https://www.3blue1brown.com/topics/neural-networks)

## 任务一：bigram 字符语言模型

**目标**：理解语言模型就是在预测下一个 token 的概率分布。

**步骤**

1. 下载 makemore 仓库中的 names.txt（约 3 万个英文名）
2. 统计所有相邻字符对的出现次数，归一化成概率表，从中采样生成新名字
3. 计算整个数据集的平均负对数似然（NLL）作为 loss
4. 改成神经网络版本：字符 one-hot 乘以权重矩阵 W，softmax 得到概率，用梯度下降最小化 NLL
5. 比较两种方法的 loss

**验收**

- ✅ 神经网络版的 loss 接近计数法的 loss
- ✅ 能生成看起来像名字的字符串

## 任务二：MLP 字符语言模型

**目标**：用嵌入向量和隐藏层，让模型看到更长的上下文。

**步骤**

1. 用前 3 个字符预测下一个字符，构造训练样本
2. 实现嵌入表 C、tanh 隐藏层和输出层，手写前向
3. mini-batch 训练，并做学习率搜索（按指数间隔试一遍，看 loss 曲线）
4. 把数据分成训练、验证、测试三份，观察过拟合
5. 把二维嵌入画出来，看看哪些字符聚在一起

**验收**

- ✅ 验证集 loss 明显低于 bigram
- ✅ 能解释训练集 loss 和验证集 loss 之间差距的含义

## 自测（周末）

1. 看到 (B, S, H) × (H, V) 能立刻说出结果是 (B, S, V)，并说清每一维的含义

## 成果

完成后新建 `showcase/w04-bigram-mlp/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 3 周](w03-autograd-pytorch.md) ｜ [第 1 章导读](README.md) ｜ [第 5 周 →](w05-backprop.md)
