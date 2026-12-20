<!-- @author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com) -->
# Sophia Stack X for AI assistants

Ready-made setups that let an AI coding assistant build and publish Stack X sites through the MCP
server every install already has.

| Folder or file | For |
|---|---|
| `claude-code/` | A Claude Code marketplace with two plugins: `sophia-stack-x` (local install, stdio) and `sophia-stack-x-remote` (one site over HTTPS). Both bring the `stack-x` skill. |
| `codex/` | `config.toml` blocks for OpenAI Codex, an `AGENTS.md` with the working rules, and a Codex plugin that carries the same skill. |
| `any-mcp-client.md` | What any other MCP client needs: Grok, Gemini, Cursor, Sophia-M, your own scripts. |
| `mcp-smoke.py` | Checks a connection from the command line: prints the tool count. |

## Claude Code

```
claude plugin marketplace add Chorozion/stack-x-assistants
claude plugin install sophia-stack-x@sophia-stack-x
claude plugin configure sophia-stack-x@sophia-stack-x
```

`configure` asks for three things: the full path to the `sophia` program, the install folder
(`--root`) and the data folder (`--data`). They are stored in your Claude Code settings, not in the
plugin. Inside Claude Code the same steps are `/plugin marketplace add`, `/plugin install` and
`/plugin configure`. `claude mcp list` should then show `plugin:sophia-stack-x:stack-x` as Connected.

For a site on a server:

```
claude plugin install sophia-stack-x-remote@sophia-stack-x
```

then set two environment variables before starting Claude Code: `SOPHIA_STACKX_URL` (the site's
address, like `https://acme.example`, no trailing slash) and `SOPHIA_STACKX_TOKEN` (a site token
with the mcp scope from Admin > API). The plugin reads both from the environment and never stores
the token.

To try a plugin for one session without installing it:
`claude --plugin-dir <clone>/claude-code/plugins/sophia-stack-x-remote`.

## Codex

Copy the block you need from `codex/config.toml` into `~/.codex/config.toml` and change the paths
or the address. For HTTP, export `SOPHIA_STACKX_TOKEN`; Codex reads it through
`bearer_token_env_var`. `codex mcp list` shows both servers. Publishing, rollback, deletes, order
actions and access changes are set to ask before they run.

For the skill: `codex plugin marketplace add Chorozion/stack-x-assistants`, then
`codex plugin add sophia-stack-x@sophia-stack-x`. Or copy `codex/AGENTS.md` into the folder you
open Codex in.

## What was tested

On 2026-12-19, against a scratch install (`sophia --root <scratch> --data <scratch>/data serve`) with
program version 0.1.0:

- `claude plugin validate --strict` passes for the marketplace and both plugins (Claude Code 2.1.332).
- Claude Code connects to both servers through the plugins: `claude mcp list` shows the stdio and
  HTTP servers as Connected. A headless `claude -p` run (Sonnet, Claude Code 2.1.332) listed 55
  tools on the local plugin and 45 on the remote one, saw the `stack-x` skill in both, and saved one
  draft page through each.
- Codex 0.153.4 with `gpt-5.6-sol` listed 55 tools over stdio and 45 over HTTP, and saved one draft
  page through each. The Codex plugin installs and enables from the local marketplace.
- `mcp-smoke.py` gives 55 and 45, and a wrong token gets `HTTP 401`.

## Privacy

These plugins talk only to the Stack X install or site address you give them. Nothing goes to
SOPHIA XT. What the assistant reads from your site goes to the AI provider you use, under that
provider's terms.

Nothing here is published to a marketplace or registry yet.
