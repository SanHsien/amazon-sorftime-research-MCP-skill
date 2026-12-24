# SellerSprite MCP v2 工具清單（31 個）

> 2026-11-28 基於 v2 endpoint（`https://mcp.sellersprite.com/v2/mcp`）實測提取。
> 全部為**扁平引數** + 嚴格 JSON Schema（`additionalProperties: false`，多餘引數直接報錯）。
> 每次呼叫返回負載頂層帶 `billing: {chargedUnits, remainingUnits?}`，須向用戶轉述扣費。
> v1→v2 對應關係見 `v1-to-v2-mapping.md`。

## ASIN 分析（11）

| 工具名 | 用途 | 必填引數 |
|--------|------|---------|
| `asin_detail` | 1~20 個 ASIN 批次詳情（標題/品牌/價格/評分/銷量/BSR/變體） | `marketplace`, `asins`（陣列） |
| `asin_sales_trend` | 月度銷量趨勢（父體/子體雙口徑） | `marketplace`, `asin`, `metrics` |
| `asin_related_list` | 站內關聯流量（組合購買/看了又看/相似對比/關聯廣告，近30天快照） | `marketplace`, `asin` |
| `keepa_trend` | Keepa 歷史趨勢（共享時間軸扁平結構：頂層 ts 陣列） | `marketplace`, `asin` |
| `asin_coreKeyword_trend` | ASIN 核心流量詞（TopN 預設 5）月度搜索量趨勢 | `marketplace`, `asin` |
| `asin_prediction_sales` | 近 N 天逐日銷量與 BSR 估算 | `marketplace`, `asin` |
| `asin_content_list` | 五點描述 + 商品主圖 | `marketplace`, `asin` |
| `bsr_prediction_sales` | 按類目節點+大類 BSR 推算日銷/月銷 | `marketplace`, `categoryId`, `bsr` |
| `ads_insights_lookup` 🆕 | SP 廣告洞察（活動/廣告組/歷史熱度） | `marketplace`, `asin` |

## 評論（2）

| 工具名 | 用途 | 必填引數 |
|--------|------|---------|
| `asin_review_list` | 標準版評論（預設≤100 條；星級/媒體/VP/Vine 過濾；**自動歸一到父體**；返回 `reviews` 鍵 + `collectionStatus` + 採集覆蓋視窗） | `marketplace`, `asin` |
| `asin_review_list_extended` | 擴充套件版（≤500 條，可能耗時約 2 分鐘，僅在明確要求時用） | `marketplace`, `asin` |

## 商品與類目（10）

| 工具名 | 用途 | 必填引數 |
|--------|------|---------|
| `asin_list` | 商品列表（59 個篩選引數：銷量/評分/上架/價格/BSR/賣家型別/尺寸/FBA 費/lqs 等） | `marketplace`（keyword/asins/categoryId 等錨點至少一個） |
| `category_search` | 類目樹/節點/命中類目查詢（**必須用葉子節點**） | `marketplace` |
| `category_trend` | 類目市場分佈/分桶統計（銷售/上架/評分/價格/賣家/A+ 影片等） | `marketplace`, `categoryId`, `metrics` |
| `category_top_list` | TopN 集中度排名（頭部商品/品牌/賣家，`dimension` 選擇） | `marketplace`, `categoryId`, `dimension` |
| `category_ai_feature_list` | 類目 AI 屬性挖掘（固定近30天） | `marketplace`, `categoryId` |
| `category_stats_list` | 按市場規模/結構指標篩選類目統計行（49 個引數） | `marketplace`, `categoryId` |
| `category_report_detail` | 類目報告明細（近30天基礎盤 / 近24個月彙總+逐月） | `marketplace`, `categoryId` |
| `category_demand_report` | 類目需求趨勢（選品指南針口徑：商品數/搜尋點選/退貨率等） | `marketplace`, `categoryId` |
| `category_demand_trend` | 類目 24 個月需求趨勢（關鍵詞分頁 ≤2000 + Top10 逐月曆史） | `marketplace`, `categoryId` |

## 關鍵詞（8）

| 工具名 | 用途 | 必填引數 |
|--------|------|---------|
| `keyword_trend` | 單詞基礎趨勢（搜尋量/購買量/購買率/同比環比；36 月時序 `series:[{date,value}]`，**收錄前月份為 null**） | `marketplace`, `keyword`, `metrics`（≤6 個） |
| `keyword_batch_info` | 批次關鍵詞當月快照（≤20 詞；不存在的詞不返回） | `marketplace`, `keywords`（陣列） |
| `keyword_related_list` | 詞找詞擴充套件（搜量/購買率/競爭度/PPC/SPR/titleDensity 等 32 引數） | `marketplace`, `seedKeyword` |
| `keyword_asin_list` | 品找詞：1~10 個 ASIN 的流量關鍵詞 + 命中明細 + 分析狀態 | `marketplace`, `asins`（陣列） |
| `keyword_conversion_analysis` | PPC 點選/轉化/ACOS/CPA/競價（timeType=WEEK/90D） | `marketplace`, `keyword`, `timeType` |
| `keyword_aba_list` | ABA 正向（keyword 錨點）/反向（asins ≤20）；含 **monopolyClickRate**（Top3 點選佔比） | `keyword` 或 `asins`（二選一，不可混用） |
| `keyword_aba_trend` | ABA 排名/搜量/Top3 點選與轉化佔比歷史（周/月；僅覆蓋頭部排名詞） | `marketplace`, `keyword` |
| `keyword_google_trend` | Google Trends 序列（Web/Shopping） | `marketplace`, `keyword` |

## 外部能力（3，目錄查詢不計費）

| 工具名 | 用途 | 必填引數 |
|--------|------|---------|
| `external_search` | 檢索可用外部資料能力目錄（Amazon 即時/社媒等） | 無 |
| `external_detail` | 某外部能力的完整入參/出參結構 | `id` |
| `external.call` | 呼叫外部能力 | `id`, `arguments` |

---

## v2 呼叫要點

1. **先握手**：initialize → 響應頭 `Mcp-Session-Id` → notifications/initialized → 之後全部帶該 header
2. **引數嚴格**：schema 外的引數直接報 `<tool> 不支援引數: xxx`；用 `mcp_call.py --list-tools` 現拉 schema
3. **解析**：優先 `result.structuredContent`；`result.isError=true` 時讀負載內 `error.message`（此時 chargedUnits=0 未扣費）
4. **計費**：負載頂層 `billing.chargedUnits/remainingUnits`，每次回覆使用者必須轉述
5. **分頁**：`page: {cursor(≤2000), size(≤100)}`；`hasMore`/`nextCursor` 判斷續頁
6. **時間視窗**：不要根據當前日期主動推斷未來週期；`keyword_trend.dateRange` 只在使用者明確要求歷史視窗時傳
