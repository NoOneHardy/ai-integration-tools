# Coding Standards

These apply to every package in the repo. Terms in **bold** are defined in `GLOSSARY.md`.

## Python

- Python 3.14. Use modern syntax: `type` aliases, `X | None`, PEP 695 generics, `match` where it reads better.
- Pyright runs in **strict** mode. Fully type every public function. Fix the types instead of writing `# type: ignore` or `cast`. When an exception is truly needed, add a comment with the reason.
- Ruff handles linting and formatting (line length 100). Use absolute imports only.
- Use `async` throughout servers. Never block the event loop: wrap sync-only libraries with `anyio.to_thread.run_sync`.
- Use `src/` layout. Keep modules small and named after domain terms from the glossary.

## MCP Servers

- Build on standalone FastMCP (ADR 0001). Each Tool is one function with a precise docstring and typed parameters. The MCP Client sees both, so write them for an agent reader.
- Give Tools verb-first names in `snake_case` (`list_events`, `send_mail`). Each Tool does one thing and returns structured data (typed models), not prose.
- Mark Tools that change Upstream Service state as such (FastMCP tool annotations: `readOnlyHint`, `destructiveHint`).
- Every server supports both transports, chosen by `MCP_TRANSPORT` (`stdio` by default, `http` in Docker). Core owns this switch.
- Tool errors are messages an agent can act on ("calendar 'work' not found; available: ..."). They never contain stack traces or secrets.

## Configuration and secrets

- All configuration comes from environment variables, through a typed settings class built on Core (pydantic-settings).
- Prefix variables per server (`CALDAV_URL`, `MAIL_IMAP_HOST`). Shared settings use the `MCP_` prefix (`MCP_TRANSPORT`, `MCP_ALLOWED_USERS`, ...).
- Every secret also accepts a `<NAME>_FILE` variant that points to a file (Docker secrets).
- Upstream Credentials and tokens never appear in logs, errors, Tool results or exceptions. Use `SecretStr`.
- Document every variable in the server's `README.md`.

## Authentication

- Over HTTP, every server requires OAuth through Core's OAuth Proxy. Unauthenticated HTTP is never offered.
- The **Allowlist** (`MCP_ALLOWED_USERS`) is mandatory in HTTP mode. A server with an empty Allowlist refuses to start, and every request is checked against it.
- Over stdio, there is no auth: the local process is trusted.
- A deployment is a **Single-User Deployment** (ADR 0002). The authenticated identity decides only *whether* access is allowed, never *whose* Upstream Service account is used.

## Core

- Code moves into Core once a second MCP Server needs it, not before.
- Core never imports from a server.
- A change to Core is a change to every server: raise their versions (see `AGENTS.md` → Workflow).

## Testing

- Tests run against **real Upstream Services** in containers, defined in `servers/<name>/compose.test.yml` (e.g. Radicale for CalDAV, GreenMail for IMAP/SMTP). CI starts them. Only mock what you can't run in a container.
- Exercise Tools through FastMCP's in-memory client (`async with Client(server)`), the same way an MCP Client calls them.
- Test names describe behaviour: `test_list_events_returns_only_the_requested_range`.
- A bug fix starts with a test that fails on the bug.

## Dependencies

- Add each dependency to the package that uses it. The Docker image for a server installs only that server and Core.
- Commit `uv.lock`. CI runs with `--frozen`.
