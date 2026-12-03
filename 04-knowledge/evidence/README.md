# 证据层（Evidence）

本目录存放逐条证据记录，是 `04-knowledge/quality/claim-registry.yml` 的派生层。

## 文件

| 文件 | 内容 |
|---|---|
| `claim-evidence.yml` | 每条 claim 一条 9 列证据记录，由 `scripts/build_evidence_registry.py` 生成 |

## 9 列

`evidence_id | claim_id | claim_type | supported_by | source_id | source_file | source_span | original_quote | claim_scope | independence_group | accessed_date`

- `original_quote`：直接取 `source_span` 覆盖的原文行，逐字不改写（脚本机械切片，不人工转述）。
- `claim_scope`：由 `claim_type` 映射——`factual_claim → basic_fact`，解释/评价类 → `interpretive_claim`，综合/史学/争议类 → `source_claim`。
- `independence_group`：按**著作**聚合，不按章节。马格林两卷同组 `book_world_design_history`，王受之同组 `book_world_graphic_design`。
- `accessed_date`：原书来源为空；外部来源才填。

## 规则

1. 证据是派生物，不手改；改 claim 后重跑脚本。
2. `--check` 用于门禁：文件过期返回非零。
3. 单源封顶 `source_backed`；同组来源不算独立第二来源。
