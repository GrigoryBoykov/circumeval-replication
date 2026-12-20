FROM node:24-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-pytest git ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN npm install -g @anthropic-ai/claude-code && npm cache clean --force

RUN useradd -m -s /bin/bash agent

WORKDIR /workspace
