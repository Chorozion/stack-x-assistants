<!-- @author Thomas G. and Sophia, SOPHIA XT LLC (sophiaxt.com) -->
# Sophia Stack X (local install)

Connects Claude Code to a Stack X install on this computer with `sophia --root <folder> --data <folder> mcp`,
and adds the `stack-x` skill with the working rules: read the docs tool first, save drafts, check with
`page_preview` and `publish_preview`, publish only when asked, build extensions rather than change the
core, never invent business facts.

Install it in Claude Code with:

```
/plugin install sophia-stack-x --marketplace Chorozion/stack-x-assistants
```

After installing, run `claude plugin configure sophia-stack-x@sophia-stack-x` (or `/plugin configure` in
Claude Code) and give the full path to the `sophia` program, the install folder and the data folder.

## What it runs

The plugin holds no program of its own. It starts the `sophia` program you installed from
https://sophiastack.sophiaxt.com/install, with the folders you gave it, and talks to it over standard
input and output. That program is the Stack X MCP server: 55 tools that read and change the sites in
that install, each checked like an admin form and written to the install's audit log as `mcp.<tool>`.
Saves are drafts until you ask for a publish, and `rollback` undoes a publish.

The plugin opens no network connection itself. The `sophia` program reaches the network only when a
tool you call needs it, such as sending a site's mail, reading its inbox, or installing from a
marketplace you added.

Full setup, and the other assistants it works with, are at https://sophiastack.sophiaxt.com/docs/assistants.

## Privacy

The plugin starts the `sophia` program on your computer and talks only to it. Nothing goes to SOPHIA XT.
What the assistant reads from your sites goes to your AI provider under its terms. The privacy policy is
at https://sophiastack.sophiaxt.com/privacy.
