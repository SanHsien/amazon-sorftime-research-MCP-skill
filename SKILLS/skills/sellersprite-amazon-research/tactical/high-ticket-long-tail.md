# 高客單長尾

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找均價≥$80 且搜尋量適中的關鍵詞（高利潤長尾市場）。

## 工具
`mcp__sellersprite__keyword_miner` — `{"request": {...}}`
`mcp__sellersprite__keyword_research` — `{"request": {...}}`

## 篩選
- 客戶端過濾 `avgPrice >= 80`
- `minSearch`: 500

## 輸出
高客單關鍵詞表 + 搜尋量/供需比/競價
