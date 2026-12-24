# 本土溢價降維

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找美國賣家銷售的高價高銷商品（中國賣家可降維競爭）。

## 工具
`mcp__sellersprite__product_research` — `{"request": {...}}`

## 篩選
- `sellerNation`: "US", `minPrice`: 25, `minUnits`: 300

## 輸出
候選 ASIN + 中美賣家價格差 + 利潤空間估算
