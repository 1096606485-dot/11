# Claim 覆盖补写（2026-12-02）

## 目标

把王受之《世界平面设计史》第 1–12 章的 claim 覆盖率从 31%（347/1115）提升到 70% 以上：
为已有知识元补写可核查陈述，不新建知识元。

## 机制

```
scripts/list_uncovered_units.py <doc_id>   → lists/chNN.json（未覆盖 KU 清单）
claims_extra_chNN.py                      → 每章 20–30 条补充 claim
scripts/check_claims.py chNN              → 结构与引用校验
render_claims.py chNN                     → 合并进 claim-registry
scripts/build_evidence_registry.py        → 自动生成 9 列证据
```

## claims_extra_chNN.py 结构

```python
CHAPTER = dict(key="ch01", tag="wgd-ch01",
               doc_id="wang-shouzhi-world-graphic-design-ch01",
               source_file="02-sources/wang-shouzhi-world-graphic-design-ch01/original.md",
               citation="王受之：《世界平面设计史》，北京：中国青年出版社，出版年未载，第1章 现代设计之前的平面设计状况。")

CLAIMS = [
    dict(slug="cuneiform-record-keeping", type="factual_claim", span="L45–L52",
         statement="楔形文字以木片刻画湿泥版，用于记录与行政，是已知最早的完整书写系统之一。",
         statement_en="Cuneiform was incised on wet clay tablets with a reed stylus and served record-keeping and administration; it is among the earliest complete writing systems.",
         supported_by=["cuneiform", "mesopotamia"]),
]
```

## 规则

1. 只写 claim；`supported_by` 必须是已存在的 slug（不新建卡）。
2. `span` 必须落在该 KU 的原文段落附近，且不超过来源总行数。
3. 陈述必须具体、可核对；一条 claim 支撑 1–2 个 KU。
4. `statement_en` 与中文同义，不扩写来源没有的内容。
5. 不用 `related_to` 之类泛化表述；claim 不是关系。
