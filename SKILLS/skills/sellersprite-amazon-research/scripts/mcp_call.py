#!/usr/bin/env python3
"""Helper to call sellersprite MCP tools — v2 (2026-11-28 升級)

v2 變化（相對 v1）：
- endpoint: https://mcp.sellersprite.com/v2/mcp（v1 已於 2026-12-08 下線）
- 必須三步握手：initialize → 取響應頭 Mcp-Session-Id → notifications/initialized
- 結果優先取 result.structuredContent（content[0].text 二次解析作為回退）
- 計費欄位負載頂層 billing.{chargedUnits, remainingUnits}，輸出末尾透出

用法:
    python mcp_call.py <tool_name> '<json-arguments>'
    python mcp_call.py --list-tools [name-substring]
"""
import sys, json, os, urllib.request, urllib.error

SECRET_KEY = os.environ.get("SELLERSPRITE_SECRET_KEY", "")
URL = os.environ.get("SELLERSPRITE_MCP_URL", "https://mcp.sellersprite.com/v2/mcp")

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

_SESSION = {"id": None, "ready": False}


def _rpc(method, params=None, notify=False, timeout=120):
    """JSON-RPC 請求：自動攜帶會話頭；SSE 響應自動回退解析。"""
    body = {"jsonrpc": "2.0", "method": method}
    msg_id = None
    if not notify:
        _rpc._id = getattr(_rpc, "_id", 0) + 1
        msg_id = body["id"] = _rpc._id
    if params is not None:
        body["params"] = params

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "secret-key": SECRET_KEY,
    }
    if _SESSION["id"]:
        headers["Mcp-Session-Id"] = _SESSION["id"]

    req = urllib.request.Request(URL, data=json.dumps(body).encode("utf-8"), headers=headers)
    try:
        resp_ctx = urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        raise SystemExit(f"❌ HTTP {e.code}: {detail}") from None
    except urllib.error.URLError as e:
        raise SystemExit(f"❌ 連線失敗: {e.reason}") from None
    with resp_ctx as resp:
        sid = resp.headers.get("Mcp-Session-Id")
        if sid:
            _SESSION["id"] = sid
        if notify:
            return None
        raw = resp.read().decode("utf-8")
        try:
            data = json.loads(raw)
        except ValueError:
            # SSE 格式：取最後一條匹配 id 的 data 行
            data = None
            for line in raw.splitlines():
                line = line.strip()
                if line.startswith("data:"):
                    try:
                        msg = json.loads(line[5:].strip())
                        if msg.get("id") == msg_id or "id" not in msg:
                            data = msg
                    except ValueError:
                        continue
            if data is None:
                raise RuntimeError("MCP 響應解析失敗（SSE）")
        return data


def ensure_session():
    """三步握手（冪等）"""
    if _SESSION["ready"]:
        return
    if not SECRET_KEY:
        raise SystemExit("❌ 未配置金鑰：設定環境變數 SELLERSPRITE_SECRET_KEY")
    res = _rpc("initialize", {
        "protocolVersion": "2025-03-26", "capabilities": {},
        "clientInfo": {"name": "mcp_call", "version": "2.0"},
    })
    server = res.get("result", {}).get("serverInfo", {})
    _rpc("notifications/initialized", notify=True)
    _SESSION["ready"] = True
    print(f"# 連線: {server.get('name', '?')} v{server.get('version', '?')}  endpoint: {URL}",
          file=sys.stderr)


def extract_payload(result):
    """從 tools/call 結果提取負載：structuredContent 優先，text 二次解析兜底"""
    sc = result.get("structuredContent")
    if sc is not None:
        return sc
    for block in result.get("content", []):
        if block.get("type") == "text":
            try:
                return json.loads(block.get("text", ""))
            except ValueError:
                return {"text": block.get("text", "")}
    return {}


def call_tool(name: str, arguments: dict):
    ensure_session()
    data = _rpc("tools/call", {"name": name, "arguments": arguments}, timeout=180)
    result = data.get("result", {})
    if "error" in data:
        return {"_error": data["error"]}
    payload = extract_payload(result)
    if result.get("isError"):
        err = payload.get("error", {}) if isinstance(payload, dict) else {}
        return {"_error": err.get("message", payload), "_tool": name}
    if isinstance(payload, dict) and payload.get("billing"):
        b = payload["billing"]
        note = f"# 計費: 本次扣 {b.get('chargedUnits')} 次"
        if b.get("remainingUnits") is not None:
            note += f"，剩餘 {b['remainingUnits']} 次"
        print(note, file=sys.stderr)
    return payload


def list_tools(substring=None):
    ensure_session()
    data = _rpc("tools/list", {})
    tools = data.get("result", {}).get("tools", [])
    print(f"# v2 工具共 {len(tools)} 個")
    for t in tools:
        if substring and substring.lower() not in t["name"].lower():
            continue
        schema = t.get("inputSchema", {})
        req = ",".join(schema.get("required", [])) or "-"
        desc = (t.get("description") or "").split("\n")[0][:60]
        print(f"- {t['name']}  必填: {req}\n    {desc}")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1] == "--list-tools":
        list_tools(sys.argv[2] if len(sys.argv) > 2 else None)
        sys.exit(0)
    name = sys.argv[1]
    args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
    result = call_tool(name, args)
    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    print()
