#!/usr/bin/env bash
# Builds the agent base image that docker/agents/compose.yaml uses.
#
# The versions must be the same as `version` of the agents in configs/*.yaml,
# and the image tag must be the same as in docker/agents/compose.yaml.
set -euo pipefail

readonly OPENCODE_VERSION=2.4.5
readonly PI_VERSION=1.8.0
readonly QWEN_CODE_VERSION=0.29.9
readonly IMAGE="ai-scientist-eval/agents:opencode-${OPENCODE_VERSION}-pi-${PI_VERSION}-qwen-${QWEN_CODE_VERSION}"

docker build \
  --build-arg "OPENCODE_VERSION=${OPENCODE_VERSION}" \
  --build-arg "PI_VERSION=${PI_VERSION}" \
  --build-arg "QWEN_CODE_VERSION=${QWEN_CODE_VERSION}" \
  -t "${IMAGE}" \
  "$(dirname "$0")"

echo "Built ${IMAGE}."
