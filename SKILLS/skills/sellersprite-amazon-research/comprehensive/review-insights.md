# 買家評論洞察

> ⚠️ **v1→v2 遷移提示（2026-11-28）**：本文基於 MCP v1 編寫，v1 已於 2026-12-08 下線。
> 呼叫時請將文中的 v1 工具名按 [`reference/v1-to-v2-mapping.md`](../reference/v1-to-v2-mapping.md) 換成 v2 等效工具，
> 引數一律扁平傳遞（v1 的 `request` 巢狀已取消），工具清單以 [`reference/tools_index.md`](../reference/tools_index.md) 為準。


深度分析買家評論，提煉痛點和改進方向。

## 使用方式

```
/review-insights [ASIN] [站點]
```

## 工具呼叫

`mcp__sellersprite__review` — 扁平引數 `{"marketplace":"US", "asin":"B0XXX"}`

**響應解析**：`result.content[0].text` 是 JSON 字串，需二次解析。

## ⚠️ review 工具限制

- **每次最多返回 20 條**（size=100 也被限制為 20）
- 評分分佈是**樣本**，不代表總體
- 報告中必須註明："僅展示最近 20 條評論，不代表總體分佈"
- 實際欄位：`content`（非 `body`）、`date`（非 `createTime`）

## 執行步驟

### 第1步: 獲取評論資料

呼叫 `mcp__sellersprite__review` 獲取 ASIN 評論資料。

### 第2步: NLP 分類分析

自行對評論內容進行 NLP 聚類：正面/負面/中性，提取痛點關鍵詞。

### 第3步: 儲存結果 + 生成報告

同時儲存原始資料和報告到 `{類別目錄}/`。

**報告結構：** 評論概覽（註明抽樣限制）→ 好評關鍵詞 → 差評痛點頻次 → 改進建議 → 競品評論對比（如有）
