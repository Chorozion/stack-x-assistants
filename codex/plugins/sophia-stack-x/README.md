<!-- @author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com) -->
# Sophia Stack X skill for Codex

Adds the `stack-x` skill: the working rules for building and publishing Sophia Stack X sites through
the Stack X MCP server. Read the reference first, save drafts, check them with `page_preview` and
`publish_preview`, publish only when asked, build extensions rather than change the core, and never
invent business facts.

The skill holds instructions only. The tools come from your own Stack X install, which you connect in
`~/.codex/config.toml`. For an install on this computer:

```toml
[mcp_servers.stack-x]
command = "/opt/sophia/sophia"
args = ["--root", "/srv/sites/example", "--data", "/srv/sites/example/data", "mcp"]
default_tools_approval_mode = "approve"

[mcp_servers.stack-x.tools.publish]
approval_mode = "prompt"
```

For one site on a server, with a site token kept in the `SOPHIA_STACKX_TOKEN` environment variable:

```toml
[mcp_servers.stack-x-remote]
url = "https://example.com/api/v1/mcp"
bearer_token_env_var = "SOPHIA_STACKX_TOKEN"
```

Stack X itself is a free download from https://sophiastack.sophiaxt.com/install. Full setup is at
https://sophiastack.sophiaxt.com/docs/assistants.

## Privacy

The skill is instructions only and sends nothing anywhere. The MCP server you connect talks only to
your own install or site, and nothing goes to SOPHIA XT. The privacy policy is at
https://sophiastack.sophiaxt.com/privacy.
