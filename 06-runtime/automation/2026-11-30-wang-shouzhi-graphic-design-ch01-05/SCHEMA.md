# 章节数据模块编写规范（王受之《世界平面设计史》第 1–5 章）

本工作包把《世界平面设计史》第 1–5 章蒸馏进同一个知识库。语义决定全部写在
`data_ch01.py` … `data_ch05.py`；构建与写回脚本是窄执行器，不会替作者做判断。

## 0. 产出

- 只写一个文件：`06-runtime/automation/2026-11-30-wang-shouzhi-graphic-design-ch01-05/data_chNN.py`
- 不改任何其他文件，不改 `02-sources/`、`04-knowledge/`。
- 写完后必须运行并通过：

```bash
cd "D:/刘道静c盘/COPYS/knowledge-distillation-workflow/06-runtime/automation/2026-11-30-wang-shouzhi-graphic-design-ch01-05"
python -I check_data.py chNN
```

要求 `errors` 为空。`warnings` 允许存在但要在交付说明里列出。

## 1. 来源与行号

- 来源：`02-sources/<doc_id>/original.md`，行号 1-based，必须与文件 `splitlines()` 完全一致。
- 图片行是独立的 `![](images/世界平面设计史/xxx.jpg)` 行；图注常紧跟其后。
- OCR 有乱码/断行的段落照常归块，不要修改原文，也不要把 OCR 乱码当成新事实。

## 2. CHAPTER

```python
CHAPTER = dict(
    key="ch02",
    doc_id="wang-shouzhi-world-graphic-design-ch02",
    source_file="02-sources/wang-shouzhi-world-graphic-design-ch02/original.md",
    title="第2章 工业时代的平面设计",
    volume="1",
    pages="未载",
    tag="wgd-ch02",
    series="world-graphic-design",
    total_lines=535,
    image_refs=50,
    citation="王受之：《世界平面设计史》，北京：中国青年出版社，出版年未载，第2章 工业时代的平面设计。",
)
```

`total_lines`、`image_refs` 见下表，必须原样使用。

| 章 | 文件 | total_lines | image_refs | doc_id | tag |
|---|---|---:|---:|---|---|
| ch01 | 第01章_01 + 第01章_02 | 1126 | 155 | wang-shouzhi-world-graphic-design-ch01 | wgd-ch01 |
| ch02 | 第02章 | 535 | 50 | wang-shouzhi-world-graphic-design-ch02 | wgd-ch02 |
| ch03 | 第03章 | 624 | 80 | wang-shouzhi-world-graphic-design-ch03 | wgd-ch03 |
| ch04 | 第04章 | 572 | 49 | wang-shouzhi-world-graphic-design-ch04 | wgd-ch04 |
| ch05 | 第05章 | 675 | 79 | wang-shouzhi-world-graphic-design-ch05 | wgd-ch05 |

## 3. BLOCKS

```python
BLOCKS = [
    dict(id="b001", start=1, end=4, type="title",
         summary="章题与题图。", no_reason="章节标题与题图，不构成独立知识对象。"),
    dict(id="b002", start=5, end=12, type="body_argument",
         summary="工业革命与新能源；瓦特蒸汽机。", cands=["james-watt", "steam-engine"]),
]
```

硬性要求：

1. **从 L1 到 `total_lines` 连续无缝**：`b001.start == 1`，后一块 `start == 前一块 end + 1`，最后一块 `end == total_lines`。
2. `type` 只能是 `title` / `body_argument` / `figure_caption` / `bibliography`。
3. 每块必须有 `summary`（一到两句中文）。
4. 每块必须二选一：`cands=[...]`（本章 UNITS 的 slug）或 `no_reason="..."`。
5. 切块按语义边界（段落组、图注组、参考文献）。图片链接行与其图注合并为 `figure_caption`；同一展品/作品的图注和正文分散时，各自归块。
6. 参考文献、注释、纯过渡句用 `no_reason`。

## 4. UNITS

```python
UNITS = [
    dict(slug="james-watt", type="person", title="詹姆斯·瓦特（James Watt）",
         name_en="James Watt", name_original="James Watt", language_original="en",
         sub_type="engineer", tags=["industrial-revolution", "steam-engine", "britain"],
         desc="英国工程师，改良蒸汽机并推动其成为工业主要动力，1760—1840 年工业革命的核心技术人物。",
         core=[("birth_death", "1736—1819"), ("occupation", "工程师、发明家"),
               ("nationality", "英国"), ("contribution_scope", "蒸汽机改良与工业动力"),
               ("representative_works", "分离式冷凝蒸汽机")], lines=(23, 25)),
]
```

字段：

- `slug`：kebab-case，英文，全库唯一（见 §6 去重）。
- `type`：`person` / `institution` / `place` / `work` / `publication` / `term` / `procedure` / `event`。
- `title`：必须是 **“中文（English）”** 形式；括号内是原文名。没有通行中文名时用音译并保留原文。
- `name_en`：纯英文（与 title 括号内一致），必填且本章不重复。
- `name_original` / `language_original`：原文名与语言，缺省用英文。
- `sub_type`：自由英文短标签，如 `printer`、`typefounder`、`poster-designer`、`periodical`、`typeface`。
- `tags`：3–6 个英文 kebab 标签，不要写 `wgd-chNN` 或 `world-graphic-design`（渲染器会自动加）。
- `desc`：40–120 汉字，只写来源支持的事实。
- `core`：4–6 个 `(字段, 值)`，见 §5。
- `lines`：该 KU 的证据行，1–6 行，必须落在**同一个 block** 内。

### §5 各类型的 core 字段约定

| type | 推荐字段 |
|---|---|
| person | birth_death, occupation, nationality, contribution_scope, representative_works |
| institution | official_name, institution_type, location, active_period, collections |
| place | location, period, significance, associated_entities |
| work | title_original, creator, year, medium, visual_features |
| publication | title_original, author, publisher, year, format |
| term | term_original, definition, origin, domain |
| procedure | procedure_type, materials, steps, period |
| event | date, location, participants, significance |

值里没有来源依据就写“来源未载”，不要编造。

## 6. 去重（重要）

仓库已有 3401 个 KU（马格林《世界设计史》全书）。同一个人/机构/作品**已经存在时不得重复建**：

```bash
ls 04-knowledge/units/*/<slug>.md
```

- 已存在 → 从 `UNITS` 删除，只在 `RELATIONS` 里作为 `target` 使用；相应 block 的 `cands` 也要删掉。
- `check_data.py` 会把“已存在”报成 error。
- 本章内部 slug / title / name_en 都不许重复。

## 7. RELATIONS

```python
RELATIONS = [
    ("james-watt", "created_by", "steam-engine", "瓦特改良蒸汽机。", "L23"),
]
```

- 5 元组：`(源 slug, 关系类型, 目标 slug, 中文说明, 证据行)`。
- 源必须是**本章 UNITS**；目标可以是本章 UNITS，也可以是仓库已有 KU。
- 关系类型必须来自受控词表。**推荐**：
  `created_by`, `authored_by`, `published_by`, `commissioned_by`, `located_at`,
  `member_of`, `uses_procedure`, `introduced_by`, `instantiates`, `operationalized_by`,
  `predecessor_of`, `successor_of`, `influenced`, `associated_institution`,
  `associated_person`, `associated_work`。
- **禁止 `part_of`**（反向链不闭合），需要“属于”时用 `member_of`。
- 说明必须具体；证据行用 `L12` 或 `L12–L18`。
- 数量目标：每章约为 KU 数的 0.9–1.3 倍；避免只建人物-作品，要有机构、地点、工艺、影响关系。
- 同一 `(源, 类型, 目标)` 不得重复。

## 8. CLAIMS

```python
CLAIMS = [
    dict(slug="steam-power-as-design-driver", type="interpretive_claim", span="L23–L40",
         statement="蒸汽动力把印刷与生产从人力/畜力约束中解放出来，是 19 世纪平面设计扩张的物质前提。",
         statement_en="Steam power freed printing and production from human and animal limits and was the material precondition for the expansion of nineteenth-century graphic design.",
         supported_by=["james-watt", "steam-engine"]),
]
```

- `type`：`factual_claim` / `interpretive_claim` / `synthetic_claim` / `evaluative_claim` / `contested_claim` / `historiographic_claim`。
- `span`：`Lx` 或 `Lx–Ly`，首行必须落在某个 block 内。
- `supported_by`：至少 1 个**本章** slug。
- 每章 10–16 条，覆盖：史实判断、作者的解释性判断、综合概括、史学/分期判断。
- 中文陈述要能独立成立，英文陈述同义。

## 9. 粒度目标

| 章 | KU 目标 | 类型重心 |
|---|---:|---|
| ch01 | 95–115 | person 45–55, place 10–15, work 10–15, publication 8–12, term 10–15, procedure 5–8 |
| ch02 | 75–90 | person 45–55, work 8–12, publication 6–10, term 6–10, procedure 6–10 |
| ch03 | 80–95 | person 50–60, institution 8–12, work 6–10, publication 6–10, term 4–8 |
| ch04 | 80–95 | person 45–55, institution 10–15, work 6–10, publication 5–8, term 6–10 |
| ch05 | 85–100 | person 50–60, institution 8–12, work 8–12, publication 6–10, term 6–10 |

原则：以“本章有实质描述”的实体为准，不追数量；宁可少而准。

## 10. 交付

1. `python -I check_data.py chNN` → `"errors": []`。
2. 回复：KU 数（按类型）、block 数、relation 数、claim 数、去重跳过的主要实体、warnings。
