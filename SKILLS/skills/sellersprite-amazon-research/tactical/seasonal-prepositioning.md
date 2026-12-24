# 季節前置爆破

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找去年同期搜尋量暴增的關鍵詞，提前佈局。

## 工具
`mcp__sellersprite__keyword_miner` — `{"request": {...}}`
`mcp__sellersprite__keyword_research_trends` — 扁平引數

## 篩選
- 去年同比環比增長 > 100%
- 當前搜尋量處於低點

## 注意
`keyword_research_trends` 欄位：`time`/`search`/`chainGrowth`/`yearlyGrowth`

## 輸出
季節性關鍵詞表 + 增長曲線 + 建議佈局時間
