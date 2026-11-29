<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->
# 第 34 周：监控、故障恢复与全链路

> 课程：ZOMI AIInfra 03 ｜ 预计用时：12–15h
> 本周产出：全链路平台

## 先读

**中文阅读（AIInfraGuide）**

- [流水线并行推理](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第6章-分布式推理/63-流水线并行推理/)
- [数据并行与专家并行](https://caomaolufei.github.io/AIInfraGuide/inference/模块四-推理优化/第6章-分布式推理/64-数据并行与专家并行/)

**课程**

- [ZOMI AIInfra 03：监控](https://infrasys-ai.github.io/aiinfra-docs/) — 中文
- [dcgm-exporter](https://github.com/NVIDIA/dcgm-exporter)
- [Prometheus 入门](https://prometheus.io/docs/introduction/overview/)
- [Grafana 文档](https://grafana.com/docs/grafana/latest/)

## 任务一：监控、故障注入和全链路演示

**目标**：把训练到上线串成一条可观测、能自动恢复的流水线。

**步骤**

1. 用 kube-prometheus-stack 部署 Prometheus + Grafana
2. 在 GPU 节点部署 dcgm-exporter，做 GPU 利用率、显存、功耗面板
3. 让推理服务暴露自定义指标：TTFT、队列长度、吞吐
4. 故障注入：训练中删除一个 worker pod，确认任务能从最近的 checkpoint 恢复
5. 串起全链路：提交训练 → 保存 checkpoint → 部署为推理服务 → 监控面板

**验收**

- ✅ 一份全链路演示文档或录屏
- ✅ 恢复过程有日志为证

## 自测（周末）

1. 某次提交后 TPOT P95 退化了 15%：说出你会怎样用 git bisect 定位提交，再用 Nsight Systems 对比前后的 trace 找原因

## 成果

完成后新建 `showcase/w34-monitoring/README.md`，格式见首页的[记录成果](../README.md#记录成果)。

---

[← 第 33 周](w33-gpu-scheduling.md) ｜ [第 4 章导读](README.md) ｜ [第 35 周 →](../05-capstone/w35-tech-report.md)
