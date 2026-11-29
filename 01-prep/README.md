<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 1 章：预备段

> Linux、PyTorch、Transformer 入门
>
> 第 1–8 周 ｜ 约 88–108h ｜ 难度 ★☆☆ ｜ 前置：会用命令行，能读懂 Python ｜ 已产出 0 / 8 周

一周一个文件，从上到下做：先读、任务（逐条对照 ✅ 验收）、周末自测。[网页版](https://lingquan11.github.io/ai-infra-plan/)里可以勾选进度，把任务一键复制给 Muse。

| 周 | 主题 | 课程 | 用时 | 硬件 | 本周产出 |
|---|---|---|---|---|---|
| [1](w01-linux-shell.md) | Linux 基础：终端与 shell | MIT Missing Semester | 10–12h | — | 可用的终端环境 + 第一个 bash 脚本 |
| [2](w02-remote-git.md) | Linux 进阶：远程、Git 与主线仓库 | MIT Missing Semester | 10–12h | — | 主线仓库 + 性能日志模板 |
| [3](w03-autograd-pytorch.md) | 自动微分与 PyTorch 基础 | Karpathy Zero to Hero 第 1 集 | 12–15h | — | micrograd + FashionMNIST 分类器 |
| [4](w04-bigram-mlp.md) | 语言模型入门：bigram 与 MLP | Karpathy makemore 第 1–2 集 | 10–12h | — | 能生成名字的 MLP 语言模型 |
| [5](w05-backprop.md) | 训练动态与手写反向传播 | Karpathy makemore 第 3–4 集 | 12–15h | — | 对反向传播计算量和激活显存的直观理解 |
| [6](w06-transformer-gpt.md) | Transformer：从注意力到 GPT | Karpathy Let's build GPT | 12–15h | — | 字符级 GPT |
| [7](w07-bpe-tokenizer.md) | Tokenizer：从零写 BPE | Karpathy Let's build the GPT Tokenizer | 10–12h | — | 自己写的 BPE（第 9 周会写正式版） |
| [8](w08-gpt2-preview.md) | 预览训练优化 + 租卡实操 | Karpathy Let's reproduce GPT-2 | 12–15h | 按小时租一张云 GPU | 第一批性能日志 + 优化清单 |

## 出口检查

第 8 周结束、进入下一章之前逐条确认：

- 能 ssh 到远程机器，用 tmux 挂训练任务，用 git 提交代码
- 不看资料写出完整的 PyTorch 训练循环（数据加载、前向、loss、反向、更新、保存 checkpoint）
- 讲清注意力中 (B, T, C) 的形状变化和因果掩码的作用
- 讲清 BPE 是怎样一步步合并出词表的

## 下一章

第 8 周的出口检查通过后进入第 2 章。

过渡问题：这些优化你已经会用了，可它们内部是怎么工作的？主线会逐个拆开。

→ [第 2 章 训练主线](../02-train/)：CS336 作业 1、2：一个模型从手写到分布式
