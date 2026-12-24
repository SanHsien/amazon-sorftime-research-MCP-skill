# 低品牌壟斷類目

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找品牌集中度低的類目（新品牌友好）。

## 工具
`mcp__sellersprite__market_research` — `{"request": {...}}`

## 篩選
- 客戶端過濾 `topBrandCrn <= 0.45`（品牌集中度≤45%）

## 輸出
低壟斷類目列表 + 市場規模/增長/競爭格局

## 注意
`topBrandCrn` 為 0~1，過濾比較 ≤ 0.45
