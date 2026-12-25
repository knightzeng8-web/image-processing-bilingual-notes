#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the bilingual knowledge-point Markdown pages from data/."""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
KNOWLEDGE = ROOT / "knowledge"


def load() -> tuple[list[dict], list[dict]]:
    chapters = json.loads((DATA / "chapters.json").read_text(encoding="utf-8"))
    points: list[dict] = []
    for path in sorted((DATA / "points").glob("*.json")):
        block = json.loads(path.read_text(encoding="utf-8"))
        points.extend(block)
    # ---- validation ----
    chapter_ids = {c["id"] for c in chapters}
    ids, slugs = set(), set()
    for p in points:
        assert p["id"] not in ids, f"duplicate id {p['id']}"
        assert p["chapter"] in chapter_ids, f"unknown chapter {p['chapter']}"
        assert (p["chapter"], p["slug"]) not in slugs, f"duplicate slug {p['slug']}"
        assert p["title_zh"].strip() and p["title_en"].strip()
        assert len(p["zh"]) == len(p["en"]), f"{p['id']}: unmatched zh/en bullets"
        assert p["zh"] and p["en"]
        ids.add(p["id"])
        slugs.add((p["chapter"], p["slug"]))
    for c in chapters:
        assert any(p["chapter"] == c["id"] for p in points), f"empty chapter {c['id']}"
    return chapters, points


def table_escape(text: str) -> str:
    return text.replace("|", "\\|")


def write_card(chapter: dict, p: dict) -> str:
    filename = f"{p['id']}-{p['slug']}.md"
    lines = [
        f"# {p['id']} · {p['title_zh']} / {p['title_en']}",
        "",
        f"[← {chapter['title_zh']}](README.md) · [All modules / 全部模块](../../README.md)",
        "",
        f"**Module / 模块：** {chapter['id']} — {chapter['title_zh']} / {chapter['title_en']}",
        "",
        "**Tags / 标签：** " + " · ".join(f"`{t}`" for t in p["tags"]),
        "",
    ]
    if p.get("formula"):
        lines += ["> **Formula / 公式：** " + "`" + p["formula"] + "`", ""]
    lines += ["## 中文", ""]
    lines += ["- " + line for line in p["zh"]]
    lines += ["", "## English", ""]
    lines += ["- " + line for line in p["en"]]
    lines += ["", "---", "", "[↑ Back to module / 返回本章](README.md) · [Index / 总目录](../../README.md)", ""]
    return "\n".join(lines)


def build() -> None:
    chapters, points = load()
    by_ch = {c["id"]: [p for p in points if p["chapter"] == c["id"]] for c in chapters}
    # canonical combined data for programmatic use
    (DATA / "knowledge-points.json").write_text(json.dumps(points, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # per chapter
    for ch in chapters:
        outdir = KNOWLEDGE / ch["slug"]
        outdir.mkdir(parents=True, exist_ok=True)
        for old in outdir.glob("*.md"):
            old.unlink()
        ps = by_ch[ch["id"]]
        rows = [
            f"# {ch['id']} · {ch['title_zh']} / {ch['title_en']}",
            "",
            "[← Index / 返回总目录](../../README.md)",
            "",
            f"**{len(ps)} knowledge points / {len(ps)} 个知识点**",
            "",
            "| ID | 中文 | English | Tags |",
            "|---|---|---|---|",
        ]
        for p in ps:
            fn = f"{p['id']}-{p['slug']}.md"
            (outdir / fn).write_text(write_card(ch, p), encoding="utf-8")
            tags = ", ".join(f"`{t}`" for t in p["tags"])
            rows.append(f"| [{p['id']}](./{fn}) | {table_escape(p['title_zh'])} | {table_escape(p['title_en'])} | {tags} |")
        rows += ["", "---", "", "[← Index / 返回总目录](../../README.md)", ""]
        (outdir / "README.md").write_text("\n".join(rows), encoding="utf-8")

    # formula sheet
    fs = [
        "# 公式速查 / Formula Sheet",
        "",
        "> 按知识卡编号索引。完整解释、符号与适用条件见对应卡片 / Indexed by card ID; see each card for full notation and conditions.",
        "",
    ]
    for ch in chapters:
        fps = [p for p in by_ch[ch["id"]] if p.get("formula")]
        if not fps:
            continue
        fs += [f"## {ch['id']} · {ch['title_zh']} / {ch['title_en']}", ""]
        for p in fps:
            fs.append(f"- **{p['id']} · {p['title_zh']} / {p['title_en']}** — `{p['formula']}`  ")
            fs.append(f"  [Card / 卡片](./knowledge/{ch['slug']}/{p['id']}-{p['slug']}.md)")
        fs.append("")
    (ROOT / "FORMULA_SHEET.md").write_text("\n".join(fs), encoding="utf-8")

    # root README
    tag_counts = Counter(t for p in points for t in p["tags"])
    tag_str = " · ".join(f"`{k}` ({v})" for k, v in tag_counts.most_common(18)) + f"\n\n*共 {len(tag_counts)} 个标签；完整列表见 `data/knowledge-points.json`。*"
    readme = [
        "# 图像处理与模式识别 · 中英双语知识点",
        "",
        "## Image Processing & Pattern Recognition · Bilingual Knowledge Points",
        "",
        "> 把课程的纯知识笔记拆成 **{n} 张独立知识卡**，每张中英对照，便于逐点自测、背专业英语和查漏补缺。".format(n=len(points)),
        "> A structured set of **{n} atomic knowledge cards**, each written in Chinese and English for self-testing, terminology practice, and quick revision.".format(n=len(points)),
        "",
        "**范围 / Scope:** 数字图像处理概述 · 图像采集 · 数字图像基础 · 图像预处理 · 图像分割 · 特征提取与选择 · 图像匹配 · 运动图像序列分析 · 变形模型 · 车牌识别示例",
        "",
        "**A note on the source / 来源说明:** 由个人课程复习笔记（纯知识版）重新拆分改写而成，不是官方教材或老师发布的官方资料；公式采用常用约定，不同教材可能有符号/分母差异。内容用于学习交流，考试范围以任课教师最新通知为准。",
        "",
        "---",
        "",
        "## 目录 / Contents",
        "",
        "| # | 模块 / Module | 课本 / Source | 知识点 | 学习阶段 |",
        "|---|---|---|---|---|",
    ]
    for ch in chapters:
        readme.append(
            f"| {ch['id']} | [{ch['title_zh']}](./knowledge/{ch['slug']}/README.md)<br>[{ch['title_en']}](./knowledge/{ch['slug']}/README.md) | {ch['textbook_chapter']} | {len(by_ch[ch['id']])} | `{ch['priority']}` |"
        )
    readme += [
        f"| | **Total / 合计** | | **{len(points)}** | |",
        "",
        "---",
        "",
        "## 怎么用 / How to use",
        "",
        "1. **先看索引**：从上面的目录进入每章 `README.md`，浏览该章知识点列表。",
        "2. **逐张自测**：打开一张卡片，先遮住 English 或中文，尝试用自己的话解释、默写公式，再对照另一种语言。",
        "3. **练公式**：打开 [FORMULA_SHEET.md](./FORMULA_SHEET.md)，按卡片编号回查推导和使用条件。",
        "4. **查术语**：打开 [GLOSSARY.md](./GLOSSARY.md) 做中英术语互译。",
        "5. **程序化使用**：所有卡片都在 [data/knowledge-points.json](./data/knowledge-points.json)，含 `id / chapter / slug / title_zh / title_en / tags / zh / en / formula` 字段，可用来做 Anki、测验或搜索。",
        "",
        "---",
        "",
        "## 建议学习路线 / Suggested learning path",
        "",
        "`01 概述 → 02 采集 → 03 图像基础 → 04 预处理 → 05 图像分割 → 06 特征 → 07 匹配 → 08 运动分析 → 09 变形模型 → 10 车牌示例`",
        "",
        "- **先打基础**：01–03（概念、相机与采样量化、直方图与距离）。",
        "- **计算与分割重点**：04 的形态学、05 的四种边缘算子；公式默写优先看 `calculation` 标签卡片。",
        "- **特征与匹配**：06 的 PCA 手算、07 的 ORB 流程与模板匹配测度。",
        "- **补充与综合**：08 光流/匹配对比、09 Snake 能量、10 车牌七步流程；最后用 FORMULA_SHEET 与 GLOSSARY 整体过一遍。",
        "",
        "---",
        "",
        "## 标签 / Tags",
        "",
        tag_str,
        "",
        "---",
        "",
        "## 仓库结构 / Repository layout",
        "",
        "```text",
        "image-processing-bilingual-notes/",
        "├── README.md                     # this index / 本索引",
        "├── FORMULA_SHEET.md              # bilingual formula quick reference",
        "├── GLOSSARY.md                   # Chinese–English terminology",
        "├── knowledge/",
        "│   ├── 01-overview/README.md     # chapter index + one Markdown file per knowledge point",
        "│   ├── ...",
        "│   └── 10-license-plate/README.md",
        "├── data/",
        "│   ├── chapters.json             # chapter metadata",
        "│   ├── points/01.json ... 10.json # editable source cards",
        "│   └── knowledge-points.json     # generated combined dataset",
        "└── scripts/build_repo.py         # regenerates all Markdown from data/",
        "```",
        "",
        "## 贡献与纠错 / Contributing",
        "",
        "发现翻译、公式或表述错误时欢迎提 Issue 或 Pull Request。修改 `data/points/*.json` 后运行：",
        "",
        "```bash",
        "python scripts/build_repo.py",
        "```",
        "",
        "即可重新生成知识卡、章节索引、公式速查和合并数据。若修改了 `GLOSSARY.md`，它不依赖生成脚本。",
        "",
        "---",
        "",
        "*Bilingual study notes for learning and discussion. / 仅供学习交流。*",
        "",
    ]
    (ROOT / "README.md").write_text("\n".join(readme), encoding="utf-8")
    print(f"Built {len(points)} knowledge cards across {len(chapters)} modules.")


if __name__ == "__main__":
    build()
