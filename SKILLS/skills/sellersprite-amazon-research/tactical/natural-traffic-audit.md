# 自然流量反查

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找自然流量佔比高的 ASIN（驗證是否為真實需求驅動）。

## 工具
`mcp__sellersprite__traffic_source` — `{"request": {"marketplace":"US", "asin":"B0XXX"}}`

## 過濾標準
- 自然流量佔比 > 60%（0~1 比較 > 0.6）

## 輸出
流量結構餅圖 + 自然/廣告/推薦佔比 + 驗證結論
