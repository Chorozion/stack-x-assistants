<!-- @author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com) -->
# Sophia Stack X (remote site)

Connects Claude Code to one Stack X site over HTTPS at `/api/v1/mcp`, and adds the `stack-x` skill.

Install it in Claude Code with:

```
/plugin install sophia-stack-x-remote --marketplace Chorozion/stack-x-assistants
```

Set two environment variables before starting Claude Code:

- `SOPHIA_STACKX_URL`: the site's address, like `https://acme.example`, with no trailing slash.
- `SOPHIA_STACKX_TOKEN`: a site token with the mcp scope. A site admin makes it under Admin > API.

The token stays in your environment; the plugin never stores it. The connection works on that one
site, and the tools that touch the server's own files (extensions, media upload, backups, inbox,
imports, marketplace installs) are not available. Use the local plugin on the server for those.

## Privacy

The plugin talks only to the site address you set. Nothing goes to SOPHIA XT. What the assistant reads
from the site goes to your AI provider under its terms.
