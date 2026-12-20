"""Check that a Sophia Stack X MCP server answers: initialize, then tools/list, then print the count.

Usage:
  python mcp-smoke.py stdio <sophia program> [args...]      e.g. ... stdio sophia --root . mcp
  python mcp-smoke.py http <url>                            token from SOPHIA_STACKX_TOKEN

Reads only. It never calls a tool and never prints the token.
@author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com)
"""
import json, os, subprocess, sys, urllib.error, urllib.request

INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "mcp-smoke", "version": "1"}}}
LIST = {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}


def over_stdio(cmd):
    """Runs the server, sends both requests on stdin, returns the parsed replies."""
    lines = "\n".join(json.dumps(m) for m in (INIT, {"jsonrpc": "2.0", "method": "notifications/initialized"}, LIST)) + "\n"
    out = subprocess.run(cmd, input=lines, capture_output=True, text=True, timeout=60)
    if out.returncode != 0 and not out.stdout:
        sys.exit("server failed: " + out.stderr.strip()[:300])
    return [json.loads(l) for l in out.stdout.splitlines() if l.strip()]


def over_http(url):
    """Posts each request with the bearer token from the environment."""
    tok = os.environ.get("SOPHIA_STACKX_TOKEN", "").strip()
    if not tok:
        sys.exit("set SOPHIA_STACKX_TOKEN to a site token with the mcp scope")
    replies = []
    for m in (INIT, LIST):
        req = urllib.request.Request(url, json.dumps(m).encode(), method="POST", headers={
            "Authorization": "Bearer " + tok, "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                replies.append(json.loads(r.read()))
        except urllib.error.HTTPError as e:
            # sx: 401 means the token is unknown, 403 that it lacks the mcp scope.
            sys.exit(f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}")
    return replies


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("stdio", "http"):
        sys.exit(__doc__)
    replies = over_stdio(sys.argv[2:]) if sys.argv[1] == "stdio" else over_http(sys.argv[2])
    by_id = {r.get("id"): r for r in replies}
    info = by_id.get(1, {}).get("result", {}).get("serverInfo", {})
    tools = by_id.get(2, {}).get("result", {}).get("tools", [])
    if not tools:
        sys.exit("no tools listed: " + json.dumps(by_id.get(2))[:300])
    print(f"{info.get('name')} {info.get('version')}: {len(tools)} tools")


if __name__ == "__main__":
    main()
