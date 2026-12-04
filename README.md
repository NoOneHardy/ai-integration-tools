# ai-integration-tools

A personal toolbox of **MCP Servers** (Toolsets) that connect AI agents (Claude, Codex, and other [MCP](https://modelcontextprotocol.io) clients) to **self-hosted services**.

Each server can run locally over stdio, or remotely as a Docker container behind your reverse proxy, secured with OAuth and an allowlist of accounts. One deployment serves one person.

## MCP Servers

| Server | Upstream Service | Status |
|---|---|---|
| CalDAV | Self-hosted CalDAV calendars | planned |
| Mail | Self-hosted mail over IMAP and SMTP | planned |

Each server lives in `servers/<name>/`, has its own version and changelog, and is published as `ghcr.io/noonehardy/<name>-mcp`.

## Using a server

> Details live in each server's README once it exists.

- **Remote (Docker):** run `ghcr.io/noonehardy/<name>-mcp:latest` behind a reverse proxy that handles HTTPS (Caddy, Traefik, nginx). Configure it with environment variables, including the OAuth login and `MCP_ALLOWED_USERS`. Then add its URL to your MCP Client, e.g. as a claude.ai Connector.
- **Local (stdio):** point your MCP Client at the server's console script; no auth needed.

Tags: `latest` and `<version>` are Releases. `dev` and `<version>-dev.<run>-<sha>` are Dev Builds of unreleased work.

## Development

Requires [uv](https://docs.astral.sh/uv/) and Docker.

```bash
uv sync --all-packages
uv run pre-commit install
uv run ruff check && uv run pyright && uv run pytest
```

This repo is set up for development with coding agents: `AGENTS.md` is the entry point for Claude Code, Codex and others. Start there, then `GLOSSARY.md`, `CODING_STANDARDS.md` and `docs/adr/`.

Branches: work goes through PRs into `develop`. Merging `develop` into `release` publishes Releases. There is no `main`.

## License

[Apache-2.0](LICENSE). You may use, modify and redistribute this code. Keep the `NOTICE` and license, and mark the files you change.
