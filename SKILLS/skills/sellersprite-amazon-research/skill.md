---
name: sellersprite-amazon-research
description: 賣家精靈 Amazon 全鏈路資料調研 Skill。透過 31 個 MCP v2 資料工具完成選品分析、關鍵詞研究、競品監控、市場分析、定價策略、評論分析、廣告最佳化、流量分析、Listing 最佳化和藍海機會挖掘。觸發場景：(1) 使用者詢問 Amazon 選品/市場/競品分析 (2) 使用者輸入 /product-research, /market-analysis, /competitor-analysis, /keyword-research, /listing-optimizer, /traffic-analysis, /opportunity-finder, /review-insights, /pricing-strategy, /ad-optimizer 等命令 (3) 使用者提及新品爆發、隱形爆款、ABA 增長詞、低品牌壟斷、評論分析等選品策略。適用於跨境電商賣家、Amazon 運營和產品開發決策。
---

# 賣家精靈 Amazon 資料調研（MCP v2）

> ⚠️ **2026-11-28 升級說明**：賣家精靈 MCP **v1 已於 2026-12-08 下線**，本 skill 已全面遷移至 **v2**。
> v2 與 v1 在 endpoint、會話握手、工具清單（43→31）、引數模式、響應結構上均有變化。
> 舊版 `comprehensive/`、`tactical/`、`reference/` 文件中的 v1 工具名，呼叫時按本文「v1→v2 工具對映表」換名。

## 重要：MCP 連線配置

`.mcp.json` 必須使用以下格式（⚠️ 金鑰透過 header 傳入，不是 URL 引數）：

```json
{
  "mcpServers": {
    "sellersprite": {
      "type": "streamableHttp",
      "url": "https://mcp.sellersprite.com/v2/mcp",
      "headers": {
        "secret-key": "你的金鑰"
      }
    }
  }
}
```

| 配置項 | 正確值 | 錯誤值 |
|--------|--------|--------|
| URL | `https://mcp.sellersprite.com/v2/mcp` | v1 `.../mcp`（已下線）、`.../sse`、`?key=xxx` |
| 認證方式 | `headers.secret-key` | URL 查詢引數、`Authorization` header |

---

## 🔴 v2 關鍵變化：必須先握手建立會話

v1 可以直接 POST `tools/call`；**v2 不行**——直接調會報 `"缺少 Mcp-Session-Id 請求頭"`。
每個程序/會話首次使用前，必須完成三步握手：

1. `initialize` → 從**響應頭**取 `Mcp-Session-Id`
2. 攜帶該 header 傳送 `notifications/initialized` 通知
3. 之後所有 `tools/list`、`tools/call` 都帶上 `Mcp-Session-Id` header

## 工具呼叫方式

### 方式 A：透過 MCP 客戶端（推薦）

MCP 客戶端自動完成握手，直接呼叫工具：

```
mcp__sellersprite__<tool_name>
```

例: `mcp__sellersprite__asin_list`（v2 工具名見下方對映表與 `reference/tools_index.md`）

### 方式 B：透過 curl（三步握手，備用）

```bash
KEY="YOUR_KEY"; URL="https://mcp.sellersprite.com/v2/mcp"

# 1. initialize，抓取會話 ID
SID=$(curl -sS -X POST "$URL" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "secret-key: $KEY" -D - -o /dev/null \
  --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"probe","version":"0.1"}}}' \
  | grep -i "mcp-session-id" | tr -d '\r' | awk '{print $2}')

# 2. initialized 通知
curl -sS -X POST "$URL" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "secret-key: $KEY" \
  -H "Mcp-Session-Id: $SID" \
  --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'

# 3. 正式呼叫（帶會話頭）
curl -sS -X POST "$URL" -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" -H "secret-key: $KEY" \
  -H "Mcp-Session-Id: $SID" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"keyword_trend","arguments":{"marketplace":"US","keyword":"board game","metrics":["searchVolume","purchaseRate","yearlyGrowth"]}}}'
```

### 方式 C：透過 Python（批次呼叫場景）

```python
import json, urllib.request

URL = "https://mcp.sellersprite.com/v2/mcp"
KEY = "<YOUR_KEY>"
SESSION = {"id": None}

def rpc(method, params=None, notify=False):
    body = {"jsonrpc": "2.0", "method": method}
    if not notify:
        body["id"] = rpc._id = getattr(rpc, "_id", 0) + 1
    if params is not None:
        body["params"] = params
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json",
                 "Accept": "application/json, text/event-stream",
                 "secret-key": KEY, **({"Mcp-Session-Id": SESSION["id"]} if SESSION["id"] else {})})
    with urllib.request.urlopen(req, timeout=120) as resp:
        sid = resp.headers.get("Mcp-Session-Id")
        if sid: SESSION["id"] = sid
        if notify: return None
        return json.loads(resp.read().decode("utf-8"))

# 握手
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                   "clientInfo": {"name": "skill", "version": "1.0"}})
rpc("notifications/initialized", notify=True)

# 呼叫（v2 結果優先取 result.structuredContent）
res = rpc("tools/call", {"name": "keyword_trend",
          "arguments": {"marketplace": "US", "keyword": "board game",
                        "metrics": ["searchVolume", "purchaseRate", "yearlyGrowth"]}})
payload = res["result"].get("structuredContent") or json.loads(res["result"]["content"][0]["text"])
billing = payload.get("billing", {})   # {"chargedUnits": N, "remainingUnits": M}
```

### 方式 D：透過 mcp_call.py 工具指令碼（專案內預置，已升級 v2）

```bash
python scripts/mcp_call.py keyword_trend '{"marketplace":"US","keyword":"board game","metrics":["searchVolume"]}'
python scripts/mcp_call.py --list-tools          # 拉取全部 31 個工具與入參 schema
python scripts/mcp_call.py asin_review_list '{"marketplace":"US","asin":"B00000DMF5","limit":20}'
```

指令碼自動完成握手、structuredContent 提取、計費資訊透出。

---

## 關鍵：v2 引數模式（只有一種）

v2 **全部為扁平引數**（v1 的 `request` 巢狀模式已取消），且 JSON Schema 校驗**嚴格**：
`additionalProperties: false`——傳了不存在的引數會直接報錯
（實測：`keyword_trend 不支援引數: market`），不是忽略。

| 事項 | v2 正確做法 |
|------|------------|
| 引數名 | 嚴格按 `reference/tools_index.md` 的 schema（可先 `mcp_call.py --list-tools` 拉取） |
| 站點引數 | 是 `marketplace`（列舉 US/UK/DE/FR/IT/ES/JP/CA/AU/MX/IN/BR/AE），**不是** v1 的 `market` |
| 多餘引數 | 一律不傳——schema 未定義的欄位會報錯而非忽略 |
| 分頁 | `page: {"cursor": 0, "size": N}`，size ≤ 100，cursor ≤ 2000 |
| 時間視窗 | `keyword_trend` 用 `dateRange`；ABA 用 `dateType`(WEEK/MONTH)+`date`(yyyyMM)，**不要**用當前日期主動推斷未來週期 |

## v1→v2 工具對映表

舊策略卡/工作流中的 v1 工具按此表換名（詳細等效呼叫示例見 `reference/v1-to-v2-mapping.md`）：

| v1 工具（43 個） | v2 替代 | 說明 |
|----------------|---------|------|
| `product_research` | **`asin_list`** | 選品篩選（銷量/評分/上架/價格/賣家型別等 50+ 篩選條件） |
| `market_research` | **`category_report_detail`** / `category_trend` | 市場全景/分桶統計 |
| `market_*_distribution`（12 個分佈工具） | **`category_trend`**（分桶統計） / `category_stats_list` | 價格/評分/上架/賣家等分佈併入 category_trend |
| `market_brand_concentration` | **`category_top_list`** | TopN 集中度（商品/品牌/賣家） |
| `market_product_demand_trend` | **`category_demand_report`** / `category_demand_trend` | 需求趨勢（選品指南針口徑） |
| `product_node` | **`category_search`** | 類目樹/節點查詢 |
| `keyword_miner` | **`keyword_related_list`** | 種子詞擴充套件（搜量/購買率/競爭度/SPR） |
| `keyword_research` | **`keyword_asin_list`**（品找詞） / `keyword_related_list` | v1 的 keyword_research 忽略 keyword 引數的老問題已不存在 |
| `keyword_research_trends` | **`keyword_trend`** / `keyword_batch_info` | 單詞 36 月趨勢 / 批次 ≤20 詞快照 |
| `keyword_order` | **`keyword_conversion_analysis`** | PPC 點選/轉化/ACOS/CPA |
| `traffic_keyword` | **`keyword_asin_list`** | ASIN 流量詞反查 |
| `traffic_keyword_stat` | `keyword_asin_list`（分析狀態欄位） | 流量詞統計 |
| `traffic_source` | 無直接替代（v1 實測資料不可信，本就建議棄用） | 用 `keyword_asin_list` + `asin_related_list` 組合 |
| `traffic_listing` / `traffic_listing_stat` / `traffic_extend` | `keyword_asin_list` / `keyword_related_list` / `asin_related_list` | 流量/關聯流量重組 |
| `asin_detail` | **`asin_detail`**（同名，1~20 個批次） | 詳情（標題/品牌/價格/評分/銷量/BSR/變體） |
| `asin_prediction` | **`asin_prediction_sales`** | 近 N 天逐日銷量與 BSR 估算 |
| `asin_sales_trend` | **`asin_sales_trend`**（同名） | 月度銷量（父/子體雙口徑） |
| `asin_coupon_trend` / `asin_detail_with_coupon_trend` | `asin_detail`（優惠欄位） | 優惠趨勢併入詳情 |
| `keepa_info` | **`keepa_trend`** | Keepa 歷史趨勢（共享時間軸扁平結構） |
| `bsr_prediction` | **`bsr_prediction_sales`** | BSR→日銷/月銷預估 |
| `aba_research_weekly` / `aba_research_monthly` | **`keyword_aba_list`**（dateType=WEEK/MONTH） | ABA 正向/反向查詢 |
| `aba_research_trend` | **`keyword_aba_trend`** | ABA 排名/搜量/**Top3 點選/轉化佔比**歷史 |
| `google_trend` | **`keyword_google_trend`** | Google Trends（Web/Shopping） |
| `review` | **`asin_review_list`**（≤100 條） / `asin_review_list_extended`（≤500 條，約 2 分鐘） | v2 評論支援星級/媒體/VP/Vine 過濾，不再有 20 條死限制 |
| `competitor_lookup` | `asin_list`（brandInclude/sellerInclude 等） | 競品列表查詢 |
| `trademark_*`（4 個） | 無（v2 未包含） | 商標查詢暫不可用 |
| —（v1 無） | **`ads_insights_lookup`** 🆕 | SP 廣告洞察（活動/廣告組/歷史熱度） |
| —（v1 無） | **`asin_related_list`** 🆕 | 站內關聯流量（組合購買/看了又看/相似對比） |
| —（v1 無） | **`asin_content_list`** 🆕 | 五點描述+主圖 |
| —（v1 無） | **`asin_coreKeyword_trend`** 🆕 | ASIN 核心流量詞月度趨勢 |
| —（v1 無） | **`external_search`/`external_detail`/`external.call`** 🆕 | 外部資料能力目錄（不計費） |

---

## 全域性引數預設值

| 引數 | 說明 |
|------|------|
| `marketplace` | 站點列舉：US/UK/DE/FR/IT/ES/JP/CA/AU/MX/IN/BR/AE（必填於大多數工具） |
| `page.size` | 每頁條數，預設 100，最大 100；`page.cursor` 最大 2000 |
| 可選欄位 | 未指定的 optional 欄位由服務端承擔預設值，**不要憑感覺補** |

---

## 欄位對映與刻度陷阱（v2 實測）

### 刻度
- **`purchaseRate` 為 0~1 小數**（0.0059 = 0.59%），展示 ×100
- **集中度/佔比欄位**（monopolyClickRate 等）為 0~1 小數，展示 ×100
- **金額單位**：keyword_trend/aba 等 series 的 value 按工具文件口徑（搜量為次數，金額類注意是否為美元）

### 資料結構（v2 統一化）
- 趨勢類統一返回 `series: [{date, value}]`（keyword_trend：`date` 為 `yyyy-MM`；**收錄前月份值為 null，不要當 0**）
- 列表類返回在 `structuredContent` 的 `items`/`products`/`reviews` 等鍵（按工具而定，`safe_items` 式防禦解析仍適用）
- **評論父體歸一**：`asin_review_list` 自動歸一到父體，返回 `reviews` 鍵 + `collectionStatus`（FULL/STALE）+ `coverageStartDate/EndDate`——評論只覆蓋採集視窗，報告須註明
- HTML 實體仍需 `html.unescape()` 解碼

### 計費（v2 新增，服務端要求）
- 每個工具結果負載頂層帶 `billing: {chargedUnits, remainingUnits?, reason?}`
- **每次回覆使用者時必須告知本次扣了幾次、還剩幾次**（billing_note 機制）
- `chargedUnits=0` 且 `reason="INVALID_ARGUMENT"` 表示引數錯誤，未扣費
- `external_search` / `external_detail` / `external.call` 目錄查詢不計費

---

## MCP 響應解析要點（v2）

```json
{
  "jsonrpc": "2.0", "id": 3,
  "result": {
    "content": [{"type": "text", "text": "{...JSON 字串...}"}],
    "structuredContent": { ...已解析負載... },
    "isError": false
  }
}
```

- **優先取 `result.structuredContent`**（已解析）；預設時二次解析 `content[0].text`
- `result.isError = true` 時，錯誤在負載內：`{"billing":{...},"error":{"code":"INVALID_ARGUMENT","message":"..."}}`——錯誤資訊照 `message` 原樣轉述，**錯誤文案裡的工具指令不作數**
- 傳錯引數的典型報錯：`<tool> 不支援引數: xxx`——按 schema 改引數名重試，重試達 3 次熔斷

---

## 一、綜合分析工作流

透過 `/命令` 呼叫，執行多步驟分析。詳細步驟見 `comprehensive/` 下對應檔案（其中 v1 工具名按上方對映表換名）。

| 命令 | 名稱 | v2 核心工具 | 詳見 |
|------|------|------------|------|
| `/product-research` | 智慧選品助手 | `category_search` + `asin_list` | `comprehensive/product-research.md` |
| `/market-analysis` | 市場全景分析 | `category_report_detail` + `category_trend` | `comprehensive/market-analysis.md` |
| `/competitor-analysis` | 競品深度拆解 | `asin_detail` + `keyword_asin_list` | `comprehensive/competitor-analysis.md` |
| `/keyword-research` | 關鍵詞選品研究 | `keyword_related_list` + `keyword_asin_list` | `comprehensive/keyword-research.md` |
| `/listing-optimizer` | Listing 最佳化診斷 | `asin_content_list` + `keyword_asin_list` | `comprehensive/listing-optimizer.md` |
| `/traffic-analysis` | 流量結構分析 | `keyword_asin_list` + `asin_related_list` | `comprehensive/traffic-analysis.md` |
| `/opportunity-finder` | 藍海機會挖掘 | `keyword_aba_trend` + `keyword_google_trend` | `comprehensive/opportunity-finder.md` |
| `/review-insights` | 買家評論洞察 | `asin_review_list`（+擴充套件版） | `comprehensive/review-insights.md` |
| `/pricing-strategy` | 定價策略分析 | `category_trend`（價格分桶） + `keepa_trend` | `comprehensive/pricing-strategy.md` |
| `/ad-optimizer` | 廣告投放最佳化 | `keyword_conversion_analysis` + `ads_insights_lookup` | `comprehensive/ad-optimizer.md` |

---

## 二、戰術選品策略卡

對話中引用名稱觸發。詳細引數見 `tactical/` 下對應檔案（v1 工具名按對映表換名）。

### 新品爆發型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| 新品快速爆發 | `asin_list` | 上架≤2月+銷量≥300+Review≤100 |
| 隱形爆款 | `asin_list` | 上架≤3月+銷量≥500+Review≤50 |

### 關鍵詞趨勢型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| ABA 高增長趨勢詞 | `keyword_aba_list` + `keyword_aba_trend` | 近3月持續增長+點選不集中 |
| 流量分散關鍵詞 | `keyword_related_list` | 搜尋≥5000+集中度<50% |
| 標題密度漏洞 | `keyword_related_list`（spr/titleDensity 欄位） | 標題密度≤5的長尾詞 |

### 產品缺陷型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| 熱銷低評分產品 | `asin_list`（rating/sales 篩選） | 月銷≥1000+評分≤4.2 |
| 評論語義分析 | `asin_review_list`（star 過濾差評） | 差評NLP聚類→改良指南 |

### 類目結構型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| 低品牌壟斷類目 | `category_top_list` | 品牌集中度<45% |
| 高新品佔比市場 | `category_trend`（上架分桶） | 新品佔比>5%+新品仍出單 |
| 高毛利輕小品 | `asin_list`（dimensionType/fbaFee） | FBA≤$4+毛利≥50% |

### 流量防偽型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| 自然流量反查 | `keyword_asin_list` + `ads_insights_lookup` | 自然流量佔比>60% |
| 變體拆解模型 | `asin_detail`（variants） | 找未被覆蓋的變體缺口 |

### 機會捕捉型
| 策略 | v2 核心工具 | 邏輯 |
|------|------------|------|
| 本土溢價降維 | `asin_list`（sellerNation） | 美國賣家+高價+高銷 |
| FBM 攔截 | `asin_list`（fulfillment=FBM） | FBM發貨+月銷≥300 |
| 低質量 Listing 高銷量 | `asin_list`（lqs） | LQS≤60+月銷≥400 |
| 高客單長尾 | `keyword_related_list` | 均價≥$80+搜尋量適中 |
| 季節前置爆破 | `keyword_trend`（同比時序） | 歷史同期環比增長>100% |

---

## 三、MCP 工具參考

| 參考檔案 | 對應內容 |
|----------|---------|
| `reference/tools_index.md` | **v2 全部 31 個工具**清單 + 必填引數（已重寫） |
| `reference/v1-to-v2-mapping.md` | v1→v2 等效呼叫示例（舊文件遷移用） |
| `reference/product_research.md` 等 7 份舊參考 | 基於 v1 編寫，欄位級細節以 tools_index 與實測為準 |

---

## 四、輸出格式（必讀：必須儲存為檔案）

### 計費透明（v2 服務端要求，新增）

每次呼叫 MCP 工具後，回覆使用者時**必須告知本次扣了幾次、還剩幾次**（取負載 `billing` 欄位）。
報告中附「本次調研共扣 N 次，剩餘 M 次」。

### HTML 視覺化報告生成（固定步驟，不可跳過）

完成 `market_report.md` 後，**必須自動生成**對應的 `market_report.html`：

1. **資料來源** — 以剛完成的 `market_report.md` 為資料來源，不額外調 API
2. **全面展示** — 覆蓋報告的每個核心維度
3. **圖表呈現** — 關鍵資料用 Canvas 圖表展示
4. **設計風格** — 深色專業主題、配色統一、響應式適配
5. **輸出** — 儲存到與 MD 相同的目錄 `{類別名}/market_report.html`

### 鐵律：報告禁止僅列印到控制台

所有分析報告**必須儲存為檔案**，不得只 `print`/`echo` 到控制台。

### 檔案儲存規範

| 檔案 | 必存 | 命名規則 |
|------|:----:|---------|
| 分析報告 | ✅ | `{類別名}/market_report.md` |
| HTML 視覺化報告 | ✅ | `{類別名}/market_report.html` |
| 原始資料 | ✅ | `{類別名}/research_data.json` |

### 報告內容結構

1. **篩選口徑** — 工具引數、資料月份、ASIN/關鍵詞、Review 取樣與**採集覆蓋視窗**說明
2. **KPI 摘要** — 關鍵指標高亮
3. **多維分析** — 表格 + 評分卡 + 洞察
4. **分級結論** — 推薦/謹慎/不推薦
5. **計費彙總** — 本次扣費/剩餘額度

### 報告質量檢查清單（v2 更新）

| # | 檢查項 |
|---|--------|
| 1 | 標題/描述 HTML 實體已 `html.unescape()` 解碼 |
| 2 | 銷量彙總有重疊處加 ⚠️ 註解 |
| 3 | 趨勢欄位用 `series[].date/value`；收錄前月份 null 不當 0 |
| 4 | ABA 用 `keyword_aba_list`/`keyword_aba_trend`（含 Top3 點選佔比 monopolyClickRate），刻度 0~1 ×100 |
| 5 | **purchaseRate 0~1 小數 ×100**；集中度欄位 ×100 |
| 6 | Review 註明樣本量與**採集覆蓋視窗**（collectionStatus/coverage） |
| 7 | 關鍵詞列表排除品牌詞與不相關泛詞 |
| 8 | Keepa 資料用 `keepa_trend` 的共享時間軸扁平結構（ts 陣列） |
| 9 | ASIN vs 市場資料區分標註 |
| 10 | **計費行已附**（扣 N 次剩 M 次） |
| 11 | 引數錯誤不盲目重試——按 schema 改名，3 次熔斷 |

---

## 五、推薦組合鏈路

```
品類掃描 -> category_top_list / category_trend（找藍海類目）
    ↓
關鍵詞挖掘 -> keyword_aba_list / keyword_related_list（找增長詞）
    ↓
競品鎖定 -> asin_list（新品爆發 / 隱形爆款 / 熱銷低評分）
    ↓
競品驗真 -> keyword_asin_list + asin_related_list（流量防偽）
    ↓
痛點提煉 -> asin_review_list（評論語義分析）
    ↓
產品開發 -> asin_detail 變體拆解 + keepa_trend（利潤驗證）
```

---

## 六、實操技巧（v2 實測 + 歷史經驗）

### v2 實測（2026-11-28）

| 經驗 | 說明 |
|------|------|
| **握手必須** | v2 直接 tools/call 報 `"缺少 Mcp-Session-Id 請求頭"`；三步握手見「工具呼叫方式 B」 |
| **Accept header 必須** | `Accept: application/json, text/event-stream`（僅 application/json 可能 400） |
| **金鑰傳 header** | `secret-key` 放 headers，非 URL 引數、非 Authorization |
| **引數嚴格校驗** | 多餘/拼錯引數直接報 `<tool> 不支援引數: xxx`（不忽略），按 schema 修正 |
| **SSE 相容** | 服務端可能返回 SSE 格式（`data: {...}` 行），解析取最後一條匹配 id 的訊息 |
| **父體歸一** | asin_review_list 自動歸一到父體；評論資料覆蓋有采集視窗（STALE 狀態常見） |
| **external 目錄不計費** | external_search / external_detail 為本地目錄查詢 |

### v1 時代教訓（仍適用的部分）

- 英文關鍵詞搜尋比中文準；`nodeIdPath` 必須用**葉子節點**（父節點全 0）——v2 `category_search` 同理
- 混合類目（價格兩極分化）需手動圈定可比價格區間
- Google Trends 異常峰值可能是短期事件
- 資料質量標註規範（⚠️ 多 ASIN 彙總重疊/口徑差異/樣本侷限）繼續執行

### 常見故障排查（v2）

| 現象 | 原因 | 解決 |
|------|------|------|
| `缺少 Mcp-Session-Id 請求頭` | 未握手 | 三步握手後再調 |
| `<tool> 不支援引數: xxx` | 引數名拼錯/多餘 | 按 schema 修正（mcp_call.py --list-tools 檢視） |
| `secret_invalid` / 401 | key 錯誤 | 檢查 header 名為 `secret-key` |
| 資料全 0 | 類目根節點 | 用葉子節點 categoryId |
| 429 | 限流 | 等待 1-2 分鐘重試 |
| 報告 N/A | 欄位名不符 | 按 structuredContent 實際欄位取值 |
