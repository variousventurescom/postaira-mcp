# Claude Code

Commands below follow Claude Code's MCP docs: https://code.claude.com/docs/en/mcp

## Sign in with Postaira (recommended)

```sh
claude mcp add --transport http postaira https://member.postaira.com/mcp
```

Then type `/mcp` inside Claude Code, pick **postaira** and finish signing in in your browser. Postaira asks you what Claude Code may see before you approve.

Choose where the server is saved with `--scope`:

```sh
# every project on this computer
claude mcp add --transport http --scope user postaira https://member.postaira.com/mcp

# this project, saved in .mcp.json for your team (each person signs in with their own account)
claude mcp add --transport http --scope project postaira https://member.postaira.com/mcp
```

Without `--scope`, the server is only available to you in the current project.

## With an API key

Create a key in Postaira (**Settings → Connected AI tools → Create API key**), set it in your shell, then:

```sh
export POSTAIRA_API_KEY=PASTE_YOUR_KEY_HERE
claude mcp add --transport http postaira https://member.postaira.com/mcp --header "Authorization: Bearer $POSTAIRA_API_KEY"
```

Your shell fills in the key when you run the command, and Claude Code stores it with the server's settings.

To share the server in a project's `.mcp.json` without writing the key into the file, reference an environment variable instead:

```json
{
  "mcpServers": {
    "postaira": {
      "type": "http",
      "url": "https://member.postaira.com/mcp",
      "headers": {
        "Authorization": "Bearer ${POSTAIRA_API_KEY}"
      }
    }
  }
}
```

## Running the dream prompt

If the connection has **Can dream**, Claude Code lists Postaira's `dream` prompt among your `/` commands as `/postaira:dream (MCP)`; typing `/mcp__postaira__dream` runs it too. If you don't see it, paste the prompt text from [docs/dreaming.md](../docs/dreaming.md#the-dream-prompt).
