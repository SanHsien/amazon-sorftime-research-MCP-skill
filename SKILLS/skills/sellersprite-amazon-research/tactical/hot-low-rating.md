# 熱銷低評分產品

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找月銷高但評分低的產品（產品缺陷機會）。

## 工具
`mcp__sellersprite__product_research` — `{"request": {...}}`

## 篩選
- `minUnits`: 1000, `maxRating`: 4.2

## 邏輯
月銷高→需求大，評分低→產品有缺陷→改進可搶佔市場。

## 輸出
候選 ASIN + 評論分析 + 痛點總結 + 改進方向
