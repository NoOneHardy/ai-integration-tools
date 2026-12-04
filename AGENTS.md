# AGENTS.md

A monorepo of MCP Servers (also called **Toolsets**) written in Python. They connect AI agents to self-hosted services. Remote MCP Servers secured with OAuth are the main target. Each server is versioned and released on its own as a Docker image.

## Read first

- `GLOSSARY.md`: the project's vocabulary. Use its terms exactly, in code, docs, issues and commits, and avoid the words it lists under _Avoid_. Note the difference between an **MCP Server** (Toolset), the unit in `servers/`, and a **Tool**, one callable operation inside it.
- `CODING_STANDARDS.md`: read before writing or reviewing code.
- `docs/adr/`: decisions already made (FastMCP, Single-User Deployments, release branching). Read the relevant ADR before proposing an alternative. Add a new ADR when a decision is hard to reverse, surprising, and the result of a real trade-off.

## Layout

```
libs/core/            Core (`aitools-core`): shared config, auth, transport. Internal, never released alone.
servers/<name>/       One MCP Server per folder (package `<name>-mcp`).
docker/Dockerfile     One image recipe for every server (`--build-arg PACKAGE=<name>-mcp`).
templates/            Starting points for new Toolsets.
.github/workflows/    ci.yml (repo-wide gate), _server.yml (reusable pipeline), <name>.yml per server.
docs/adr/             Architecture Decision Records.
```

### MCP Server layout

Every `servers/<name>/` contains:

- `pyproject.toml`: package `<name>-mcp`, its own `version`, a console script `<name>-mcp`, and `aitools-core` as a workspace dependency
- `src/<name>_mcp/` and `tests/`
- `CHANGELOG.md`: one `## [x.y.z]` section per version, used as the GitHub Release notes
- `README.md`: its Tools, configuration variables, and a `docker-compose.yml` example behind a reverse proxy
- `compose.test.yml` (when the tests need an Upstream Service): real Upstream Services for the tests, started by CI

…and a workflow at `.github/workflows/<name>.yml`, copied from `templates/server-workflow.yml`.

## Commands

```bash
uv sync --all-packages        # install every workspace package + dev tools
uv run ruff check --fix       # lint
uv run ruff format            # format
uv run pyright                # strict typecheck
uv run pytest                 # tests (start servers/<name>/compose.test.yml first when it exists)
uv run pre-commit install     # once per clone: run the checks on every commit
```

Add a dependency to the package that uses it (`uv add --package <name>-mcp <dep>`), never to the root.

## Workflow

1. Design sessions end at a shared understanding. `/to-spec` creates the GitHub issues and `/implement` does the implementation. The user runs both.
2. All work starts from a GitHub issue, created as described in `docs/agents/issue-tracker.md`. Commit with the `commit` skill (Claude Code). Other agents follow its format: `<gitmoji> <imperative lowercase subject> (#<issue>)`, one line, no body or trailers.
3. Branch from `develop` as `<type>/<issue>-<slug>` (e.g. `feat/12-caldav-list-events`) and open a PR into `develop`. Only finished work lands on `develop`.
4. In every PR that changes `servers/<name>/` or `libs/core/`, raise the version of each affected server (a Core change affects every server) and add an entry to its `CHANGELOG.md`.
5. After a PR is merged, check out `develop` and pull it, so the local copy has the merged state. Then delete the branches (local and remote) and worktrees created for that change.
6. A PR from `develop` into `release` publishes Releases. There is no `main` branch.

## CI/CD

- Every merge to `develop` publishes a Dev Build image `<version>-dev.<run>-<sha7>` and `dev`, with no git tag.
- Every merge to `release` publishes `<version>` and `latest`, plus the git tag `<name>-v<version>` and a GitHub Release.
- Images are pushed to `ghcr.io/<owner>/<name>-mcp`, and also to `$CUSTOM_REGISTRY` when the `CUSTOM_REGISTRY`, `CUSTOM_REGISTRY_USERNAME` and `CUSTOM_REGISTRY_PASSWORD` secrets are set.
- The version guard fails when a server's version is already released. To overwrite a release on purpose, run the server's workflow manually on `release` with **force** ticked.

## Agent skills

### Issue tracker

GitHub Issues via `gh`, with gitmoji titles and the issue type always set (Bug / Feature / Task). See `docs/agents/issue-tracker.md`.

### Triage labels

The default five: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one root `GLOSSARY.md` and `docs/adr/` shared by every MCP Server. See `docs/agents/domain.md`.
