# 評論語義分析

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


深度分析差評，聚類痛點並生成產品改良指南。

## 工具
`mcp__sellersprite__review` — 扁平引數 `{"marketplace":"US", "asin":"B0XXX"}`

## ⚠️ 限制
- 每次最多 20 條，分析結果需註明"基於樣本"
- 實際欄位：`content`(評論)、`date`(日期)

## 步驟
1. 呼叫 `review` 獲取評論
2. 過濾 1-3 星差評，NLP 聚類
3. 統計各痛點頻次

## 輸出
痛點聚類表 + 各痛點頻率 + 改進建議優先順序
