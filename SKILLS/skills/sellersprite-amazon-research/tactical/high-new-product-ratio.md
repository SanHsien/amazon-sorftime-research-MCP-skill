# 高新品佔比市場

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找新品佔比高且新品仍能出單的類目。

## 工具
`mcp__sellersprite__market_research` — `{"request": {...}}`
- `newProduct`: 6

## 篩選
- 客戶端過濾 `l6NewRatio > 0.05`（新品佔比>5%）

## 輸出
高新品佔比類目 + 市場規模/趨勢/競爭

## 注意
`l6NewRatio` 為 0~1，過濾 > 0.05
