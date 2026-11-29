<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 6 周：Transformer：从注意力到 GPT

> 课程：Karpathy Let's build GPT ｜ 预计用时：12–15h
> 本周产出：字符级 GPT

## 先读

**中文阅读（AIInfraGuide）**

- [Transformer 架构：快速入门篇](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/transformer架构快速入门/)
- [Transformer 全貌及代码实现](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/32-transformer全貌及代码实现/)
- [Self-Attention 机制深入理解](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/33-self-attention机制深入理解/)

**课程**

- [3Blue1Brown：Transformer 与注意力（神经网络系列后几章）](https://www.3blue1brown.com/topics/neural-networks)
- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [论文：Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [《动手学深度学习》第 10 章 注意力机制](https://zh.d2l.ai/chapter_attention-mechanisms/index.html) — 中文
- [Karpathy：Let's build GPT: from scratch](https://www.youtube.com/watch?v=kCc8FmEb1nY)

## 任务一：从零写字符级 GPT

**目标**：亲手搭出一个 decoder-only Transformer 并训练它。

**步骤**

1. 下载 tiny shakespeare（约 1MB 文本），做字符级编码和 90/10 的训练、验证划分
2. 先写 bigram 基线，搭好训练和采样框架
3. 实现单头自注意力：Q、K、V 投影，缩放点积，下三角因果掩码，softmax
4. 扩展为多头注意力，加上前馈层、残差连接和 LayerNorm（pre-norm），组成 block
5. 堆叠多个 block，加入位置嵌入和 dropout，训练并采样生成文本
6. 每加一个部件，就记录一次验证集 loss

**验收**

- ✅ 生成的文本有莎士比亚剧本的格式和词汇
- ✅ 能画出一个 block 内张量形状 (B, T, C) 的变化，并讲清因果掩码的作用

**提示**：先用很小的配置（2 层、64 维）在 CPU 上调通，再放大。

## 成果

完成后新建 `showcase/w06-transformer-gpt/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 5 周](w05-backprop.md) ｜ [第 1 章导读](README.md) ｜ [第 7 周 →](w07-bpe-tokenizer.md)
