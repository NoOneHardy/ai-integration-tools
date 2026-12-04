# AI Integration Tools

A personal toolbox of MCP servers that connect AI agents to self-hosted services. One glossary is shared by every server in this repo.

## Language

### Protocol

**MCP** (Model Context Protocol):
The open protocol through which an AI agent discovers and calls capabilities offered by an external program.
_Avoid_: Plugin protocol, tool protocol

**MCP Server**:
A program that speaks MCP and exposes capabilities (Tools, Resources, Prompts) of one Upstream Service to an MCP Client. The unit of delivery in this repo: one MCP Server per folder, versioned and released on its own.
_Also_: **Toolset** (an equally valid synonym that fits the toolbox picture, as in "add a new toolset")
_Avoid_: Integration tool, integration, plugin, connector (as a synonym)

**Tool**:
One named, callable operation that an MCP Server offers, such as `create_event` or `send_mail`. Never the server as a whole.
_Avoid_: Function, command, action, endpoint

**Resource**:
Read-only data that an MCP Server makes available for an MCP Client to load into context, addressed by URI.

**Prompt**:
A reusable, parameterised message template that an MCP Server offers for the user to invoke.

**MCP Client**:
The program on the agent side that connects to an MCP Server, such as Claude Code, Claude Desktop, claude.ai or Codex.
_Avoid_: Host, consumer, agent (when you mean the connecting program)

**Local MCP Server**:
An MCP Server that the MCP Client launches as a child process on the same machine and talks to over stdio.
_Avoid_: stdio server, desktop server

**Remote MCP Server**:
An MCP Server that runs as a long-lived network service and that MCP Clients reach over HTTP. The primary deployment target of this repo.
_Avoid_: Web MCP, hosted MCP, cloud MCP

**Connector**:
claude.ai's product name for a Remote MCP Server registered in a user's account. Use it only when talking about that registration, never as a name for the server itself.

### Services

**Upstream Service**:
The self-hosted system an MCP Server gives agents access to, such as a CalDAV calendar server or an IMAP/SMTP mail server.
_Avoid_: Backend, target, provider

**Single-User Deployment**:
One running instance of an MCP Server that acts for exactly one person, against that person's Upstream Service account.
_Avoid_: Tenant, instance (when you mean the whole deployment)

**Upstream Credentials**:
The username, password or token an MCP Server uses to log in to its Upstream Service. They are separate from the credentials the MCP Client uses to reach the MCP Server.

### Authentication

**Identity Provider** (IdP):
The service that knows who a person is and lets them log in, such as GitHub, Google or a self-hosted Keycloak or Authentik.
_Avoid_: Auth provider, login provider

**Authorization Server**:
The OAuth role that issues access tokens to MCP Clients. For our Remote MCP Servers it is the OAuth Proxy, not the Identity Provider itself.

**Resource Server**:
The OAuth role that accepts or rejects access tokens. Every Remote MCP Server is a Resource Server.

**OAuth Proxy**:
An Authorization Server built into a Remote MCP Server. Toward MCP Clients it acts as a full OAuth server, and it hands the actual login off to an Identity Provider that couldn't do the client-facing part alone.

**Dynamic Client Registration** (DCR):
An MCP Client registering itself with an Authorization Server automatically, without anyone creating an OAuth app for it by hand. claude.ai and other MCP Clients expect it.

**Allowlist**:
The configured set of Identity Provider accounts that may use a Single-User Deployment. Every other account is refused, even after a successful login.

### Delivery

**Release**:
A published version of one MCP Server, built from the `release` branch, with a git tag and a GitHub Release. What people are meant to install and host.
_Avoid_: Stable, prod build

**Dev Build**:
A Docker image of one MCP Server built from `develop`. It is finished work that has not been released yet. It gets no git tag.
_Avoid_: Nightly, snapshot, pre-release (as the name)

**Core**:
The internal shared package that every MCP Server builds on. It is never released on its own.
_Avoid_: Common, shared, utils
