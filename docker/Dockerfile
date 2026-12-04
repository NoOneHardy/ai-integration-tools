# Shared image for every MCP Server. Build from the repo root:
#   docker build -f docker/Dockerfile --build-arg PACKAGE=caldav-mcp -t caldav-mcp .
# Only PACKAGE and its workspace dependencies (Core) are installed.

ARG PYTHON_VERSION=3.14

FROM ghcr.io/astral-sh/uv:python${PYTHON_VERSION}-trixie-slim AS build
ARG PACKAGE
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=0
WORKDIR /app
COPY . .
RUN test -n "${PACKAGE}" || (echo "build arg PACKAGE is required" >&2; exit 1)
RUN uv sync --frozen --no-dev --no-editable --package "${PACKAGE}"

FROM python:${PYTHON_VERSION}-slim-trixie
ARG PACKAGE
ENV PATH="/app/.venv/bin:${PATH}" \
    MCP_TRANSPORT=http \
    MCP_ENTRYPOINT=${PACKAGE}
RUN useradd --system --uid 10001 --no-create-home mcp
COPY --from=build --chown=mcp:mcp /app/.venv /app/.venv
USER mcp
EXPOSE 8000
# Each server package exposes a console script named after the package.
CMD ["/bin/sh", "-c", "exec \"$MCP_ENTRYPOINT\""]
