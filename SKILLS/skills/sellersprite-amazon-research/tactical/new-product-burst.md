# 新品快速爆發

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找上架不久但銷量已快速攀升的新品。

## 工具
`mcp__sellersprite__product_research` — `{"request": {...}}`

## 篩選引數
- `minUnits`: 300, `maxRatings`: 100, `minUnitsCr`: 正增長
- 按 `units` 降序

## 邏輯
上架≤2月 + 月銷量≥300 + Review≤100 → 已驗證市場需求，評論門檻低。

## 輸出
新品 ASIN 列表 + 銷量/價格/評分/BSR 對比 + 進入可行性分析

## 注意
響應欄位用 `units`(銷量)、`revenue`(銷售額)、`ratings`(評分)
