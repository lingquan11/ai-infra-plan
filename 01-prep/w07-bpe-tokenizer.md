<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 7 周：Tokenizer：从零写 BPE

> 课程：Karpathy Let's build the GPT Tokenizer ｜ 预计用时：10–12h
> 本周产出：自己写的 BPE（第 9 周会写正式版）

## 先读

**中文阅读（AIInfraGuide）**

- [Tokenization 与词嵌入](https://caomaolufei.github.io/AIInfraGuide/prerequisites/模块一-前置知识/transformer/39-tokenization与词嵌入/)

**课程**

- [Karpathy：Let's build the GPT Tokenizer](https://youtu.be/zduSFxRajkE)
- [minbpe 仓库（含练习说明）](https://github.com/karpathy/minbpe)

## 任务一：实现字节级 BPE tokenizer

**目标**：理解大模型如何把文本切成 token，为第 9 周的正式版打基础。

**步骤**

1. 理解 Unicode 码点和 UTF-8 编码，把文本转成字节序列（0–255）
2. 统计相邻字节对的频次，把最频繁的一对合并成新 token 并记录合并规则，重复到目标词表大小
3. 实现 encode：按学到的合并顺序把字节序列压缩成 token
4. 实现 decode：把 token 还原为字节，再解码为文本
5. 加入 GPT-2 风格的正则预切分：先把文本切成词块，再在块内做 BPE
6. 支持特殊 token（例如 <|endoftext|>），它不参与合并
7. 在几 MB 的文本上训练一个约 1000 的词表

**验收**

- ✅ 任意文本都满足 decode(encode(x)) == x
- ✅ 能解释为什么需要预切分

## 成果

完成后新建 `showcase/w07-bpe-tokenizer/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 6 周](w06-transformer-gpt.md) ｜ [第 1 章导读](README.md) ｜ [第 8 周 →](w08-gpt2-preview.md)
