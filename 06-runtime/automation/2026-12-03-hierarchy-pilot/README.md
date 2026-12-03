# 层级挂载试点（2026-12-03）

## 范围

- Topic：`topics/art-nouveau-poster-language.md`（主 Theme `V.2`）
- 计划：`plan.yml`（`topic-membership-plan-v1`，base commit `4e975fe`）
- 方式：Topic 文件显式 KU 链接 + 逐对象语义审查；`existing_hierarchy_policy: merge`
- 结果：26 个 KU、26 条 membership、0 拒绝

## 文件

- `plan.yml`：已审计划（含 Topic sha256、role/scope 覆盖）
- `dry-run.json` / `dry-run.diff`：写盘前预检
- `apply.json` / `apply.diff`：实际写回结果与 diff

## 角色分布

| role | 数量 |
|---|---:|
| key_institution | 4 |
| key_person | 7 |
| term_anchor | 6 |
| historical_context | 1 |
| representative_work | 2 |
| source_publication | 6 |

## 边界

只新增层级字段与 Topic 成员链接；不修改描述、claim、证据或关系。其余 4490 个单元仍未挂载，需逐对象审查后分批处理。
