# Base image of the task containers in Setups B, C and D. It has the programs
# that the default installation of each agent adds, so that all agents run with
# the same tools and Harbor does not install an agent in each trial.
#
# The versions must be the same as `version` of the agents in configs/*.yaml.
# Build it with docker/agents/build.sh.
FROM ubuntu:24.04

ARG OPENCODE_VERSION
ARG PI_VERSION
ARG QWEN_CODE_VERSION

# The task Dockerfiles install python3 and ca-certificates. The default agent
# installation adds curl, nodejs and npm with the recommended packages (no
# --no-install-recommends), which include git, gcc, g++, make and openssh-client.
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y \
       python3 ca-certificates curl nodejs npm \
    && rm -rf /var/lib/apt/lists/*

# Node.js 22 from nvm, at the path where Harbor's agent commands load it
# (`. ~/.nvm/nvm.sh`). Same nvm version as harbor/agents/installed/node_install.py.
SHELL ["/bin/bash", "-o", "pipefail", "-c"]
RUN curl -sSfo- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.2/install.sh | env -u NODE_VERSION bash \
    && . "$HOME/.nvm/nvm.sh" \
    && nvm install 22 \
    && nvm alias default 22 \
    && npm install -g --ignore-scripts "@earendil-works/pi-coding-agent@${PI_VERSION}" \
    && npm install -g "@qwen-code/qwen-code@${QWEN_CODE_VERSION}" \
    && npm install --prefix "$HOME/.harbor/agents/opencode-v2" --no-audit --no-fund "@opencode/cli@${OPENCODE_VERSION}" \
    && pi --version && qwen --version \
    && "$HOME/.harbor/agents/opencode-v2/node_modules/.bin/opencode2" --version \
    && npm cache clean --force
