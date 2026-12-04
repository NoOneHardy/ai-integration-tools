# Standalone FastMCP as the MCP Server framework

Every MCP Server in this repo is built on the standalone [FastMCP](https://gofastmcp.com) framework (v4.x, Apache-2.0, built on the official `mcp` SDK v2), not directly on the official `mcp` Python SDK. Remote MCP Servers with OAuth are our main target. FastMCP's `OAuthProxy` and ready-made providers (GitHub, Google, Keycloak, generic OIDC proxy) let an MCP Client that needs Dynamic Client Registration log in through an Identity Provider that doesn't support it. With the bare SDK we would have to build that ourselves. We accept the dependency on a third-party framework in exchange.

## Consequences

- One server can run over stdio or Streamable HTTP; the transport is chosen at runtime.
- FastMCP has no built-in "only these users may log in" setting. We enforce the allowlist ourselves in the shared core package.
