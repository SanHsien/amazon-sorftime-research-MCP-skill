# ABA 高增長趨勢詞

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


透過 ABA 資料發現近 3 月持續增長的關鍵詞。

## 工具
`mcp__sellersprite__keyword_research` — `{"request": {...}}`
`mcp__sellersprite__keyword_research_trends` — 扁平引數 `{"marketplace":"US", "keyword":"..."}`

## 篩選邏輯
- 近 3 月搜尋排名持續上升
- `monopolyClickRate` < 50%（0~1 比較 < 0.5）
- `supplyDemandRatio` 20-80

## 輸出
高增長關鍵詞表 + 搜尋量趨勢 + 競爭度 + PPC 競價

## 注意
`keyword_research_trends` 欄位：`time`/`search`/`chainGrowth`(環比)
