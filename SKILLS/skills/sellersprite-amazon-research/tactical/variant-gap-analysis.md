# 變體拆解模型

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


分析競品變體覆蓋，找未被覆蓋的變體缺口。

## 工具
`mcp__sellersprite__asin_detail` — 扁平引數 `{"marketplace":"US", "asin":"B0XXX"}`

## 步驟
1. 獲取 ASIN 變體資訊（顏色/尺寸/款式）
2. 分析競品變體覆蓋矩陣
3. 標記缺口

## 輸出
變體覆蓋矩陣 + 缺口分析 + 建議補充的變體
