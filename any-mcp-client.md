<!-- @author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com) -->
# Connecting any MCP client to Sophia Stack X

Stack X speaks the Model Context Protocol two ways. Any assistant that can use MCP tools can drive
it: Claude, Codex, Grok, Gemini, Cursor, VS Code, Sophia-M, or a script of your own. This page
gives the facts a client needs. The Claude Code and Codex folders next to it have ready-made setups.

## Pick a transport

Use **stdio** when the assistant runs on the same computer as the install. It gets every tool (55),
including the ones that touch the server's files: extensions, media upload, backups, the inbox,
imports and marketplace installs.

Use **HTTP** when the assistant runs anywhere else, or when it is a hosted model that can only
reach a URL. It is bound to one site and gets 45 tools; the ten local-only ones are left out.

## stdio

The client starts this program and talks to it over standard input and output:

```
sophia --root <install folder> --data <data folder> mcp
```

`--root` is the folder with `extensions/` in it. `--data` defaults to `<root>/data`, so you can leave
it out when that is where the data lives. On Windows the program is `sophia.exe`; give its full
path if it is not on PATH, and check that the `sophia` on PATH really is Stack X and not another
tool with the same name.

Most clients take a JSON entry shaped like this (the outer key varies: `mcpServers`, `servers`,
`context_servers`):

```json
{
  "mcpServers": {
    "stack-x": {
      "command": "/opt/sophia/sophia",
      "args": ["--root", "/srv/sites/acme", "--data", "/srv/sites/acme/data", "mcp"]
    }
  }
}
```

Messages are newline-delimited JSON-RPC 2.0. The server answers `initialize`, `ping`,
`tools/list` and `tools/call`. It offers tools only, no resources or prompts.

## HTTP

```
POST https://<site address>/api/v1/mcp
Authorization: Bearer <site token>
Content-Type: application/json
```

The token is a site API key with the **mcp** scope. A site admin makes it under Admin > API; only
site admins can tick that scope, because an agent token can publish and handle orders. It starts
with `sxt_`, is shown once, and can be revoked on the same screen.

The endpoint takes one JSON-RPC message per POST (no batches) and answers with plain
`application/json`, which is the simple form of MCP's streamable HTTP transport. Notifications get
`202 Accepted`. A GET answers `405`, so clients that look for a server-sent event stream fall back
cleanly. There is no OAuth: set the `Authorization` header yourself. A client that starts an OAuth
sign-in after a `401` has not been given the header.

A JSON entry for clients that take remote servers:

```json
{
  "mcpServers": {
    "stack-x": {
      "type": "http",
      "url": "https://acme.example/api/v1/mcp",
      "headers": { "Authorization": "Bearer ${SOPHIA_STACKX_TOKEN}" }
    }
  }
}
```

Keep the token in an environment variable or the client's secret store. Whether `${...}` is
expanded depends on the client; Claude Code expands it, and Codex has `bearer_token_env_var` for
the same job. If yours does neither, use its own secret setting rather than pasting the token in.

On a remote connection the `site` argument is filled in for you, and asking for another site is
refused. These tools are missing: `media_upload`, `extension_new`, `extension_check`, `backup`,
`backups`, `mail_outbox`, `import_site`, `market_install`, `inbox_list`, `inbox_read`.

## Hosted models (Grok and others)

A model running in a provider's cloud cannot start a program on your computer, so it needs the
HTTP endpoint at a public HTTPS address. Give the provider's MCP setting the URL and the bearer
token, and keep the token out of the prompt text. If the assistant instead runs through a desktop
or command-line client on your machine, that client can use stdio like any other.

## Sophia-M and other in-house agents

An agent on the same machine as the install uses stdio. One elsewhere uses HTTP with its own token,
so you can revoke it without touching other agents.

## Check a connection

`mcp-smoke.py` in this folder uses only the Python standard library. It runs `initialize` and
`tools/list` and prints the tool count:

```
python mcp-smoke.py stdio /opt/sophia/sophia --root /srv/sites/acme mcp
SOPHIA_STACKX_TOKEN=... python mcp-smoke.py http https://acme.example/api/v1/mcp
```

Expect 55 tools over stdio and 45 over HTTP.

## Rules every agent should follow

Call the `docs` tool first. Saves are drafts unless the agent sets a state. Check a page with
`page_preview`, run `publish_preview` before `publish`, and use `rollback` if a publish goes wrong.
Never invent business facts; leave the field empty and ask the owner. Build an extension rather
than changing the core. Every write lands in the audit log as `mcp.<tool>`. The `AGENTS.md` in the
`codex` folder holds the same rules as a file you can hand to any agent.
