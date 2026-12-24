# 隱形爆款

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找上架不久、銷量高但評論極少的產品。

## 工具
`mcp__sellersprite__product_research` — `{"request": {...}}`

## 篩選引數
- `minUnits`: 500, `maxRatings`: 50

## 邏輯
上架≤3月 + 月銷≥500 + Review≤50 → 極低評論高銷量訊號。

## 輸出
候選 ASIN 列表 + 流量來源分析 + 風險提示
