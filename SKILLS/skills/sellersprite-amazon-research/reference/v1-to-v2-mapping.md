# v1 → v2 遷移對映（等效呼叫示例）

> 供 `comprehensive/`、`tactical/`、`reference/` 舊文件遷移使用：舊文件中的 v1 工具名按本表換成 v2 等效呼叫。
> v1 endpoint（`https://mcp.sellersprite.com/mcp`）已於 2026-12-08 下線，**不要再調**。

## 呼叫方式變化

| 事項 | v1 | v2 |
|------|----|----|
| Endpoint | `https://mcp.sellersprite.com/mcp` | `https://mcp.sellersprite.com/v2/mcp` |
| 會話 | 直調 tools/call 即可 | **必須握手**（initialize→Mcp-Session-Id→initialized） |
| 引數 | 一部分 `{"request": {...}}` 巢狀 | **全部扁平**，且嚴格 schema 校驗 |
| 站點引數 | `marketplace` | `marketplace`（列舉擴充套件到 13 站點） |
| 結果解析 | `result.content[0].text` 二次解析 | **優先 `result.structuredContent`** |
| 計費 | 無 | 負載頂層 `billing.{chargedUnits, remainingUnits}`，須轉述使用者 |
| 判成功 | 負載內 `code: "OK"` | `result.isError = false`（負載結構因工具而異） |

## 工具對映與等效呼叫示例

### 選品 / 商品

```text
v1: product_research  {"request": {"marketplace":"US", "nodeIdPath":"...", "size":50, ...篩選}}
v2: asin_list         {"marketplace":"US", "categoryId":"...", "sales":{"min":300}, "page":{"cursor":0,"size":50}}

v1: competitor_lookup {"request": {"marketplace":"US", "brandInclude":"Anker", ...}}
v2: asin_list         {"marketplace":"US", "brandInclude":["Anker"], ...}   # brandInclude 為陣列

v1: product_node      {"request": {"marketplace":"US", "keyword":"wireless microphone"}}
v2: category_search   {"marketplace":"US", "keyword":"wireless microphone"}  # 仍須用葉子節點 categoryId
```

### 市場全景（v1 的 15 個 market_* 工具 → v2 的 5 個 category_* 工具）

```text
v1: market_research                    → v2: category_report_detail {"marketplace":"US","categoryId":"...","dataRange":...}
v1: market_research_statistics          → v2: category_stats_list（49 個篩選引數）
v1: market_price_distribution           → v2: category_trend {"metrics":["priceDistribution"]}（分桶統計）
v1: market_brand_concentration          → v2: category_top_list {"dimension":"brand"}
v1: market_product_concentration        → v2: category_top_list {"dimension":"product"}
v1: market_seller_concentration         → v2: category_top_list {"dimension":"seller"}
v1: market_rating_distribution 等       → v2: category_trend 對應 metrics
v1: market_listing_date_distribution    → v2: category_trend（上架分桶）
v1: market_seller_country_distribution  → v2: category_trend（賣家所屬地）
v1: market_product_demand_trend         → v2: category_demand_report / category_demand_trend
```

### 關鍵詞

```text
v1: keyword_miner            {"request": {"marketplace":"US","keyword":"lavalier microphone wireless","size":100}}
v2: keyword_related_list     {"marketplace":"US","seedKeyword":"lavalier microphone wireless","page":{"size":100}}

v1: keyword_research         （v1 忽略 keyword 引數，返回全域性熱詞）
v2: keyword_asin_list        {"marketplace":"US","asins":["B0XXX"]}      # 品找詞，按 ASIN 反查
或  keyword_related_list     {"marketplace":"US","seedKeyword":"..."}    # 詞擴充套件

v1: keyword_research_trends  {"marketplace":"US","keyword":"..."}
v2: keyword_trend            {"marketplace":"US","keyword":"...",
                              "metrics":["searchVolume","purchaseVolume","purchaseRate","yearlyGrowth","threeMonthGrowth"]}
    # 返回 series:[{date,value}]；舊文件的 time/search 欄位名已廢棄
或  keyword_batch_info       {"marketplace":"US","keywords":["詞1","詞2"]}   # ≤20 詞當月快照

v1: keyword_order            → v2: keyword_conversion_analysis {"marketplace":"US","keyword":"...","timeType":"WEEK"}
```

### 流量

```text
v1: traffic_keyword          {"request": {...}}        → v2: keyword_asin_list {"marketplace":"US","asins":["B0XXX"]}
v1: traffic_keyword_stat     （扁平）                   → v2: keyword_asin_list（返回整組分析狀態欄位）
v1: traffic_source           （v1 實測資料不可信）       → v2: 無直接替代；用 keyword_asin_list + asin_related_list
v1: traffic_listing/stat     → v2: asin_related_list    {"marketplace":"US","asin":"B0XXX"}   # 關聯流量（近30天快照）
v1: traffic_extend           → v2: keyword_related_list（區間篩選引數更豐富）
```

### ABA / 趨勢

```text
v1: aba_research_weekly   {"request":{...}}   → v2: keyword_aba_list {"marketplace":"US","keyword":"...","dateType":"WEEK"}
v1: aba_research_monthly  {"request":{...}}   → v2: keyword_aba_list {"marketplace":"US","keyword":"...","dateType":"MONTH","date":"202610"}
v1: aba_research_trend    （舊文件警告只有 searches/rank 欄位）
                            → v2: keyword_aba_trend {"marketplace":"US","keyword":"..."}
                              # v2 增強：返回 Top3 點選/轉化佔比（monopolyClickRate 等），刻度 0~1
v1: google_trend          {"request":{...}}   → v2: keyword_google_trend {"marketplace":"US","keyword":"..."}
```

### ASIN / Keepa / 評論

```text
v1: asin_detail            {"marketplace":"US","asin":"B0XXX"}
v2: asin_detail            {"marketplace":"US","asins":["B0XXX"]}        # 改為陣列，可批次 1~20

v1: asin_prediction        → v2: asin_prediction_sales {"marketplace":"US","asin":"B0XXX"}
v1: keepa_info             → v2: keepa_trend {"marketplace":"US","asin":"B0XXX"}
    # v1 取 buyBox/bsr 陣列；v2 為共享時間軸扁平結構（頂層 ts 陣列），欄位口徑見工具 schema

v1: review                 {"marketplace":"US","asin":"B0XXX"}   # 最多 20 條，size 無效
v2: asin_review_list       {"marketplace":"US","asin":"B0XXX","limit":100}   # ≤100 條，可 star/hasMedia/vine 過濾
或  asin_review_list_extended  （≤500 條，約 2 分鐘，僅在明確要求時用）
    # v2 自動歸一到父體；返回 reviews 鍵 + collectionStatus + coverage 視窗——報告必須註明採集覆蓋範圍
```

### v2 獨有新增（v1 無）

```text
ads_insights_lookup    {"marketplace":"US","asin":"B0XXX"}   # SP 廣告洞察
asin_related_list      {"marketplace":"US","asin":"B0XXX"}   # 組合購買/看了又看/相似對比
asin_content_list      {"marketplace":"US","asin":"B0XXX"}   # 五點描述+主圖
asin_coreKeyword_trend {"marketplace":"US","asin":"B0XXX"}   # 核心流量詞月度趨勢
bsr_prediction_sales   {"marketplace":"US","categoryId":"...","bsr":1234}
external_search / external_detail / external.call              # 外部資料能力目錄（不計費）
```

### v2 未包含（v1 有，暫不可用）

```text
trademark_list / trademark_detail / trademark_stats / trademark_country_list   # 商標查詢，v2 未收錄
```
