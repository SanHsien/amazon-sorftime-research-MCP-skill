# 流量分散關鍵詞

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找搜尋量大但點選集中度低的關鍵詞（藍海詞）。

## 工具
`mcp__sellersprite__keyword_miner` — `{"request": {...}}`

## 篩選引數
- `minSearch`: 5000
- 客戶端過濾 `monopolyClickRate < 0.5`（集中度<50%）

## 輸出
藍海關鍵詞表 + 搜尋量/購買率/競價/供需比

## 注意
`monopolyClickRate` 為 0~1，過濾比較 < 0.5
