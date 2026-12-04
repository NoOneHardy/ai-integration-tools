# aitools-core

Core is the internal package every MCP Server in this repo depends on. It holds the configuration loading, the auth setup (OAuth Proxy and Allowlist) and the transport selection that all servers share. It is never released on its own: it ships inside each server's Docker image.

Code moves into Core only once a second MCP Server needs it.
