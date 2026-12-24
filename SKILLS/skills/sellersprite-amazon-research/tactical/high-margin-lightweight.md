# 高毛利輕小品

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


找 FBA 運費低、毛利高的輕小商品。

## 工具
`mcp__sellersprite__product_research` — `{"request": {...}}`

## 篩選
- `maxFba`: 4, `minProfit`: 0.5, `fulfillment`: "FBA"

## 輸出
候選商品 + 銷量/價格/利潤/運費 + 進入建議
