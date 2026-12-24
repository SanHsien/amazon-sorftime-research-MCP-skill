# 標題密度漏洞

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找標題密度低的長尾詞（競品未最佳化的關鍵詞）。

## 工具
`mcp__sellersprite__keyword_miner` — `{"request": {...}}`

## 篩選
- `minSearch`: 500
- 客戶端過濾 `titleDensity <= 5`

## 輸出
低標題密度詞表 + 搜尋量 + 建議埋詞位置

## 注意
結合 `keyword_research` 驗證需求趨勢
