# One deployment serves one user

Each running instance of an MCP Server serves exactly one person. That person's Upstream Credentials come from deployment configuration, and OAuth only decides *who may use* the instance. It never chooses *whose* mailbox or calendar is accessed. A second person runs their own instance, usually their own Docker container. We rejected multi-user deployments: they need per-user credential storage, encryption at rest and onboarding flows, which is far more complexity than a personal toolbox justifies.
