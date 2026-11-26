# Security

## Reporting a vulnerability

If you find a security problem in Postaira AI memory (the MCP server at `member.postaira.com/mcp`, the REST API, sign-in for AI tools, or the access rules described in these docs), please contact us through https://postaira.com rather than opening a public issue.

Tell us what you found, how to reproduce it, and what someone could do with it. Please don't access other people's data, run tests that could harm the service, or share the problem publicly before we've had a chance to fix it.

## Keeping your own setup safe

- Treat API keys (they start with `pa_live_`) like passwords. Keep them in environment variables or a secrets manager, never in code you commit.
- Give each tool only the access it needs. New connections can't read notes or dream until you allow it.
- If a key leaks, revoke it in **Settings → Connected AI tools**. It stops working on its next request. Then create a new one.
