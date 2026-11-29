#!/usr/bin/env python3
"""从 plan.json 和各章 showcase/ 生成仓库里的全部文档。

用法（仓库根目录）：
    python scripts/build_docs.py          # 重新生成文档
    python scripts/build_docs.py --check  # 只检查，不写文件（CI 用）

生成什么：
    README.md                首页：一张章节表 + 如何开始
    <章>/README.md           章节导读：逐周表、出口检查、下一章（每章唯一的入口）
    <章>/wNN-<英文短名>.md   每周一个文件：先读、任务、自测、成果

数据源（唯一）：
    学习路线 ← plan.json（网页 index.html 也读它）
    成果     ← <章>/showcase/wNN-<英文短名>/README.md（目录存在，就表示这一周的产出已完成）

生成的文件第一行带 GENERATED 标记，不要手动修改。
手写、不会被覆盖的内容：<章>/showcase/wNN-*/ 和 <章>/notes/。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://lingquan11.github.io/ai-infra-plan/"
MAIN_REPO = "https://github.com/lingquan11/AI-Infra-Learning"
GENERATED = "<!-- 由 scripts/build_docs.py 生成，不要手动修改；改路线请改 plan.json，加成果请在 showcase/ 下建目录 -->"
GENERATED_PREFIX = "<!-- 由 scripts/build_docs.py 生成"  # 认旧版本生成的文件，用来清理
CN_NUM = "一二三四五六七八九十"

# 每章的补充信息：plan.json 里没有、首页和章节导读要用的内容。
CHAPTERS = {
    "prep": {
        "dir": "01-prep",
        "stars": "★☆☆",
        "prereq": "会用命令行，能读懂 Python",
        "gain": "字符级 GPT、自己写的 BPE、第一批性能日志",
        "next": "第 8 周的出口检查通过后进入第 2 章",
    },
    "train": {
        "dir": "02-train",
        "stars": "★★★",
        "prereq": "第 1 章出口检查",
        "gain": "完整的 Transformer LM、自写 FlashAttention、手写 DDP、1 → N 卡扩展效率曲线",
        "next": "本章训练的模型，就是第 3 章推理引擎的对象",
    },
    "infer": {
        "dir": "03-infer",
        "stars": "★★★",
        "prereq": "第 2 章",
        "gain": "带 KV cache、continuous batching 和分页 KV cache 的推理引擎，压测报告",
        "next": "本章的推理服务在第 4 章部署到集群上",
    },
    "cluster": {
        "dir": "04-cluster",
        "stars": "★★☆",
        "prereq": "第 2、3 章",
        "gain": "运行在 K8s 上的推理服务、可调度的训练与推理、全链路平台",
        "next": "第 2–4 章的性能日志汇成第 5 章的技术报告",
    },
    "cap": {
        "dir": "05-capstone",
        "stars": "★★☆",
        "prereq": "第 1–4 章",
        "gain": "技术报告、第一个开源 PR",
        "next": "",
    },
}

# 每周文件的英文短名（文件名：wNN-<短名>.md）。plan.json 加了新周而这里没有时，文件名只用 wNN。
SLUGS = {
    "w01": "linux-shell", "w02": "remote-git", "w03": "autograd-pytorch", "w04": "bigram-mlp",
    "w05": "backprop", "w06": "transformer-gpt", "w07": "bpe-tokenizer", "w08": "gpt2-preview",
    "w09": "tokenizer-estimate", "w10": "transformer-lm", "w11": "training-baseline",
    "w12": "ablation-baseline", "w12x": "minitorch", "w13": "profiling-roofline", "w14": "cuda-gemm",
    "w15": "triton-memory", "w16": "flashattn-forward", "w17": "flashattn-backward",
    "w18": "collectives-ddp", "w19": "fsdp", "w20": "tp-pp", "w21": "review-train",
    "w22": "kv-cache", "w23": "continuous-batching", "w24": "paged-attention", "w25": "quantization",
    "w26": "speculative-decoding", "w27": "serving-benchmark", "w28": "vllm-pd", "w29": "review-infer",
    "w30": "cluster-network", "w31": "checkpoint-storage", "w32": "k8s-basics",
    "w33": "gpu-scheduling", "w34": "monitoring", "w35": "tech-report", "w36": "open-source-pr",
}

# 以前的目录结构里放手写内容的位置：还在就报错，提示挪到新位置。
LEGACY_HANDWRITTEN = {"lecture/notes": "notes"}


# ---------- 小工具 ----------

def key_of(w: dict) -> str:
    return w.get("k") or f"w{int(w['n']):02d}"


def label(w: dict) -> str:
    """表格里的周号：可选周写"可选"。"""
    return "可选" if w.get("opt") else str(int(w["n"]))


def week_name(w: dict) -> str:
    return "可选周" if w.get("opt") else f"第 {int(w['n'])} 周"


def heading(w: dict) -> str:
    """周标题：可选周的标题里已经写了"（可选 +2 周）"，不再加周号。"""
    return w["title"] if w.get("opt") else f"{week_name(w)}：{w['title']}"


def fmt_hours(h: str | None) -> str | None:
    """"12–15" → "12–15h"，"10–15，共 2 周" → "10–15h，共 2 周"，"按需" 不变。"""
    return re.sub(r"^(\d+–\d+)(?=，|$)", r"\1h", h) if h else h


def week_file(w: dict) -> str:
    k = key_of(w)
    return f"{k}-{SLUGS[k]}.md" if k in SLUGS else f"{k}.md"


def cell(text) -> str:
    return str(text if text not in (None, "") else "—").replace("|", "\\|").replace("\n", " ")


def link_item(x: dict) -> str:
    s = f"[{x['t']}]({x['u']})" if x.get("u") else x["t"]
    return s + (f" — {x['d']}" if x.get("d") else "")


def hours_range(weeks: list[dict]) -> tuple[int, int, list[str]]:
    """常规周的计划用时加总，以及没算进去的部分（可选周、缓冲周）。"""
    lo = hi = 0
    extra = []
    for w in weeks:
        m = re.fullmatch(r"(\d+)–(\d+)", w.get("hours", ""))
        if m and not w.get("opt"):
            lo, hi = lo + int(m[1]), hi + int(m[2])
        else:
            extra.append("可选周另计" if w.get("opt") else "缓冲周按需")
    return lo, hi, list(dict.fromkeys(extra))


def done_count(c: dict, shows: dict) -> str:
    return f"{sum(1 for w in c['weeks'] if key_of(w) in shows)} / {len(c['weeks'])}"


# ---------- 读数据 ----------

def load() -> tuple[list[dict], dict]:
    plan = json.loads((ROOT / "plan.json").read_text(encoding="utf-8"))
    chapters = []
    for i, s in enumerate(plan["segments"], 1):
        if s["id"] not in CHAPTERS:
            sys.exit(f"plan.json 的阶段 {s['id']} 在 build_docs.py 的 CHAPTERS 里没有对应设置")
        weeks = [w for w in plan["weeks"] if w["seg"] == s["id"]]
        chapters.append({**s, **CHAPTERS[s["id"]], "no": i, "weeks": weeks})
    for i, c in enumerate(chapters):
        c["next_ch"] = chapters[i + 1] if i + 1 < len(chapters) else None
        c["bridge"] = next((w["bridge"] for w in reversed(c["weeks"]) if w.get("bridge")), None)
        c["gate"] = next((w for w in reversed(c["weeks"]) if w.get("gate")), None)
    return chapters, plan


def scan_showcase(chapters: list[dict]) -> tuple[dict, list[str]]:
    """返回 {周 key: 成果信息} 和问题列表。"""
    found, problems = {}, []
    for c in chapters:
        keys = {key_of(w): w for w in c["weeks"]}
        sc = ROOT / c["dir"] / "showcase"
        if not sc.is_dir():
            continue
        for d in sorted(p for p in sc.iterdir() if p.is_dir()):
            m = re.match(r"(w\d{2}x?)(?:-|$)", d.name)
            if not m or m[1] not in keys:
                problems.append(f"{c['dir']}/showcase/{d.name}：目录名要以本章某一周的编号开头（如 {next(iter(keys))}-xxx）")
                continue
            readme = d / "README.md"
            if not readme.exists():
                problems.append(f"{c['dir']}/showcase/{d.name}：缺少 README.md")
                continue
            text = readme.read_text(encoding="utf-8")
            title = next((ln[2:].strip() for ln in text.splitlines() if ln.startswith("# ")), d.name)
            summary = next((re.sub(r"^\*\*结论\*\*[：:]\s*", "", ln).strip()
                            for ln in text.splitlines() if ln.startswith("**结论**")), "")
            found[m[1]] = {"dir": d.name, "title": title, "summary": summary,
                           "chapter": c, "week": keys[m[1]]}
    return found, problems


def legacy_problems(chapters: list[dict]) -> list[str]:
    out = []
    for c in chapters:
        for old, new in LEGACY_HANDWRITTEN.items():
            if (ROOT / c["dir"] / old).exists():
                out.append(f"{c['dir']}/{old}/：目录结构已改，请把里面的文件挪到 {c['dir']}/{new}/")
    return out


# ---------- 生成 ----------

def root_readme(chapters: list[dict], plan: dict, shows: dict) -> str:
    lo = sum(hours_range(c["weeks"])[0] for c in chapters)
    hi = sum(hours_range(c["weeks"])[1] for c in chapters)
    first = chapters[0]["weeks"][0]
    first_link = f"{chapters[0]['dir']}/{week_file(first)}"
    regular = sum(1 for w in plan["weeks"] if not w.get("opt"))
    L = [GENERATED, "# AI Infra 36 周学习计划", "",
         f"从 Linux 和 PyTorch 入门，一路做到算子、分布式训练、推理服务和集群平台。"
         f"{regular} 周分 {len(chapters)} 章（另有一个可选的 2 周），合计约 {lo}–{hi} 小时。"
         f"[网页版]({SITE})可以勾选进度、写笔记，把每个任务一键复制给 Muse，让它带你一步步做。", "",
         "## 章节", "",
         "| 章节 | 周次 | 内容 | 收获 | 用时 | 难度 | 已产出 |", "|---|---|---|---|---|---|---|"]
    for c in chapters:
        clo, chi, _ = hours_range(c["weeks"])
        L.append(f"| [第 {c['no']} 章 {c['name']}]({c['dir']}/) | {c['from']}–{c['to']} | {cell(c['desc'])} | "
                 f"{cell(c['gain'])} | {clo}–{chi}h | {c['stars']} | {done_count(c, shows)} |")
    L += ["", "用时按每周计划用时加总，缓冲周（按需）和可选周不计入。逐周任务、出口检查和过渡问题在各章导读里。", "",
          "## 如何开始", "",
          f"1. 从[第 1 周]({first_link})开始，在网页版或仓库里读都行",
          "2. 每周一个文件，从上到下做：先读 AIInfraGuide 的中文文章建立直觉，再看课程补深度 → 做任务，"
          "逐条对照 ✅ 验收 → 周末自测",
          f"3. 第 2 周配好[主线仓库 AI-Infra-Learning]({MAIN_REPO})，之后的代码都放在那里",
          "4. 每完成一周，在本章 `showcase/` 记一项成果（格式见下）", "",
          "先修：一台能联网的电脑（Windows 用 WSL2 + Ubuntu，第 1 周会装好），能读写基本的 Python。"
          "第 8 周起需要按小时租用云 GPU，硬件需求写在每周文件开头。", "",
          "## 记录成果", "",
          "完成一周后新建 `<章>/showcase/wNN-<英文短名>/README.md`，名字和那一周的文件一致"
          "（如 `02-train/showcase/w13-profiling-roofline/`），不超过 30 行，依次写：", "",
          "- `# 标题`；**问题**：这一周想回答什么；**做法**：环境、规模、测量方法；结果：表或图",
          "- `**结论**：一句话`，这一行会收进章节导读",
          "- 边界：能说明什么、不能说明什么；数据与复现：原始数据放在同一目录，代码链接到主线仓库的具体 commit", "",
          "然后运行 `python scripts/build_docs.py`，上表的「已产出」和章节导读会自动更新。", "",
          "## 维护", "",
          "- 路线只改 `plan.json`（网页版 `index.html` 也读它），改完运行 `python scripts/build_docs.py`；"
          "CI 会运行 `--check`，忘了重新生成会报错",
          "- 手写的只有各章的 `showcase/wNN-*/`（成果）和 `notes/`（笔记），其余 Markdown 都由脚本生成", "",
          "> 课程信息按 2025–2026 学年的版本整理，2026 年 11 月核对过链接；各课程每年改版，以官网为准。"
          "实践任务的说明是按课程作业要求改写的等效描述，不是原作业文本。"
          "中文阅读来自 AIInfraGuide（caomaolufei/AIInfraGuide），它还在持续更新，标着「提纲」的章节暂时只有大纲；"
          "术语或写法与课程不一致时，写代码以课程为准。"]
    return "\n".join(L) + "\n"


def chapter_readme(c: dict, shows: dict) -> str:
    lo, hi, extra = hours_range(c["weeks"])
    hours = f"约 {lo}–{hi}h" + (f"（{'，'.join(extra)}）" if extra else "")
    L = [GENERATED, f"# 第 {c['no']} 章：{c['name']}", "", f"> {c['desc']}", ">",
         f"> 第 {c['from']}–{c['to']} 周 ｜ {hours} ｜ 难度 {c['stars']} ｜ 前置：{c['prereq']} ｜ "
         f"已产出 {done_count(c, shows)} 周", "",
         f"一周一个文件，从上到下做：先读、任务（逐条对照 ✅ 验收）、周末自测。"
         f"[网页版]({SITE})里可以勾选进度，把任务一键复制给 Muse。", "",
         "| 周 | 主题 | 课程 | 用时 | 硬件 | 本周产出 |", "|---|---|---|---|---|---|"]
    for w in c["weeks"]:
        out = cell(w.get("out")) + (" ✅" if key_of(w) in shows else "")
        L.append(f"| [{label(w)}]({week_file(w)}) | {cell(w['title'])} | {cell(w.get('src'))} | "
                 f"{cell(fmt_hours(w.get('hours')))} | {cell(w.get('gpu'))} | {out} |")
    done = [shows[key_of(w)] for w in c["weeks"] if key_of(w) in shows]
    if done:
        L += ["", "## 成果", ""]
        L += [f"- {week_name(s['week'])} · [{s['title']}](showcase/{s['dir']}/)"
              + (f"：{s['summary']}" if s["summary"] else "") for s in done]
    if c["gate"]:
        L += ["", "## 出口检查", "", f"{week_name(c['gate'])}结束、进入下一章之前逐条确认：", ""]
        L += [f"- {g}" for g in c["gate"]["gate"]]
    nxt = c["next_ch"]
    if nxt:
        L += ["", "## 下一章"]
        if c["next"]:
            L += ["", f"{c['next']}。"]
        if c["bridge"]:
            L += ["", f"过渡问题：{c['bridge']}"]
        L += ["", f"→ [第 {nxt['no']} 章 {nxt['name']}](../{nxt['dir']}/)：{nxt['desc']}"]
    return "\n".join(L) + "\n"


def week_page(c: dict, w: dict, shows: dict, prev: tuple | None, nxt: tuple | None) -> str:
    k = key_of(w)
    meta = [f"课程：{w['src']}" if w.get("src") else "",
            f"预计用时：{fmt_hours(w['hours'])}" if w.get("hours") else "",
            f"硬件：{w['gpu']}" if w.get("gpu") else ""]
    L = [GENERATED, f"# {heading(w)}", "", "> " + " ｜ ".join(m for m in meta if m)]
    if w.get("out"):
        L += [f"> 本周产出：{w['out']}"]
    L += [""]
    if w.get("read") or w.get("theory"):
        L += ["## 先读", ""]
        if w.get("read"):
            L += ["**中文阅读（AIInfraGuide）**", ""] + [f"- {link_item(x)}" for x in w["read"]] + [""]
        if w.get("theory"):
            L += ["**课程**", ""] + [f"- {link_item(x)}" for x in w["theory"]] + [""]
    for i, t in enumerate(w.get("tasks", [])):
        L += [f"## 任务{CN_NUM[i]}：{t['t']}", ""]
        if t.get("goal"):
            L += [f"**目标**：{t['goal']}", ""]
        if t.get("steps"):
            L += ["**步骤**", ""] + [f"{j}. {s}" for j, s in enumerate(t["steps"], 1)] + [""]
        if t.get("done"):
            L += ["**验收**", ""] + [f"- ✅ {d}" for d in t["done"]] + [""]
        if t.get("hint"):
            L += [f"**提示**：{t['hint']}", ""]
    if w.get("check"):
        L += ["## 自测（周末）", ""] + [f"{j}. {s}" for j, s in enumerate(w["check"], 1)] + [""]
    wrap = []
    if w.get("gate"):
        wrap.append("对照本章导读里的[出口检查](README.md#出口检查)逐条确认")
    if w.get("bridge") and c["next_ch"]:
        wrap.append("读一下[过渡问题](README.md#下一章)，带着它进入下一章")
    if wrap:
        L += ["## 本章收尾", "", "本周做完后，" + "，再".join(wrap) + "。", ""]
    L += ["## 成果", ""]
    if k in shows:
        L += [f"已产出：[{shows[k]['title']}](showcase/{shows[k]['dir']}/)", ""]
    else:
        L += [f"完成后新建 `showcase/{k}-{SLUGS.get(k, '<英文短名>')}/README.md`，"
              "格式见首页的[记录成果](../README.md#记录成果)。", ""]

    def nav(target: tuple, arrow_left: bool) -> str:
        tc, tw = target
        path = week_file(tw) if tc is c else f"../{tc['dir']}/{week_file(tw)}"
        return f"[← {week_name(tw)}]({path})" if arrow_left else f"[{week_name(tw)} →]({path})"

    links = ([nav(prev, True)] if prev else []) + [f"[第 {c['no']} 章导读](README.md)"] \
        + ([nav(nxt, False)] if nxt else [])
    L += ["---", "", " ｜ ".join(links)]
    return "\n".join(L) + "\n"


def build() -> tuple[dict[Path, str], list[str]]:
    chapters, plan = load()
    shows, problems = scan_showcase(chapters)
    problems += legacy_problems(chapters)
    files = {ROOT / "README.md": root_readme(chapters, plan, shows)}
    order = [(c, w) for c in chapters for w in c["weeks"]]
    for c in chapters:
        files[ROOT / c["dir"] / "README.md"] = chapter_readme(c, shows)
    for i, (c, w) in enumerate(order):
        prev = order[i - 1] if i > 0 else None
        nxt = order[i + 1] if i + 1 < len(order) else None
        files[ROOT / c["dir"] / week_file(w)] = week_page(c, w, shows, prev, nxt)
    return files, problems


def stale_generated(files: dict[Path, str]) -> list[Path]:
    """以前生成、现在不再生成的文件（比如改了短名、换了目录结构）。"""
    out = []
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts or p in files:
            continue
        with p.open(encoding="utf-8") as f:
            if f.readline().startswith(GENERATED_PREFIX):
                out.append(p)
    return sorted(out)


def broken_links(files: dict[Path, str], stale: list[Path]) -> list[str]:
    problems = []
    texts = {p: t for p, t in files.items()}
    for p in ROOT.rglob("*.md"):
        if ".git" not in p.parts and p not in texts and p not in stale:
            texts[p] = p.read_text(encoding="utf-8")
    for p, text in sorted(texts.items()):
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            path = (p.parent / urllib.parse.unquote(target.split("#")[0])).resolve()
            if not path.exists() and path not in files:
                problems.append(f"{p.relative_to(ROOT).as_posix()}：失效链接 {target}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="只检查，不写文件")
    args = parser.parse_args()
    files, problems = build()
    stale = stale_generated(files)
    changed = [p for p, t in files.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if args.check:
        problems += [f"{p.relative_to(ROOT).as_posix()}：和 plan.json / showcase 不同步" for p in changed]
        problems += [f"{p.relative_to(ROOT).as_posix()}：已不再生成，应删除" for p in stale]
    else:
        for p in changed:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(files[p], encoding="utf-8")
        for p in stale:
            p.unlink()
            d = p.parent
            while d != ROOT and not any(d.iterdir()):  # 顺手删掉清空的旧目录（lab/、lecture/ 等）
                d.rmdir()
                d = d.parent
        print(f"已生成 {len(files)} 个文件（更新 {len(changed)} 个，删除 {len(stale)} 个）")
    problems += broken_links(files, stale)
    for p in problems:
        print("✗ " + p)
    if not problems:
        print("✓ 文档与 plan.json、showcase/ 同步，相对链接全部有效")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
