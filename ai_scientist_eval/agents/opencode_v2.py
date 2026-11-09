"""OpenCode v2 for Harbor: installs a GitHub release instead of the npm package.

Harbor's OpenCode agent runs `npm i -g opencode-ai@<version>`, and npm has no 2.x.
It also passes --dangerously-skip-permissions, which v2 replaced with --auto, and
--model before `run`, which v2 accepts only after it. A small wrapper named `opencode`
translates both, so Harbor's run() is unchanged.
"""

from typing import override

from harbor.agents.installed.opencode import OpenCode
from harbor.environments.base import BaseEnvironment

DEFAULT_VERSION = "2.2.6"

WRAPPER = r"""#!/bin/bash
args=()
model=""
while [ $# -gt 0 ]; do
  case "$1" in
    --) args+=("$@"); break ;;
    --model=*) model="$1" ;;
    run) args+=(run); [ -n "$model" ] && args+=("$model"); model="" ;;
    --dangerously-skip-permissions) args+=(--auto) ;;
    *) args+=("$1") ;;
  esac
  shift
done
exec /usr/local/lib/opencode-v2/opencode "${args[@]}"
"""


class OpenCodeV2(OpenCode):
    @override
    async def install(self, environment: BaseEnvironment) -> None:
        await self.ensure_system_dependencies(
            environment, ("curl", "bash", "coreutils")
        )
        version = (self._version or DEFAULT_VERSION).removeprefix("v")
        base = f"https://github.com/anomalyco/opencode/releases/download/v{version}"
        await self.exec_as_root(
            environment,
            command=(
                "set -euo pipefail; "
                'case "$(uname -m)" in aarch64|arm64) arch=arm64;; *) arch=x64;; esac; '
                'musl=""; if ldd --version 2>&1 | grep -qi musl; then musl=-musl; fi; '
                'asset="opencode-linux-${arch}${musl}.tar.gz"; '
                "cd /tmp; "
                f'curl -fsSL -o "$asset" "{base}/$asset"; '
                f'curl -fsSL -o SHA256SUMS "{base}/SHA256SUMS"; '
                'grep " \\*\\?$asset$" SHA256SUMS | sha256sum -c -; '
                "mkdir -p /usr/local/lib/opencode-v2; "
                'tar -xzf "$asset" -C /usr/local/lib/opencode-v2; '
                'rm -f "$asset" SHA256SUMS; '
                f"cat > /usr/local/bin/opencode <<'WRAPPER'\n{WRAPPER}WRAPPER\n"
                "chmod +x /usr/local/bin/opencode; "
                "opencode --version"
            ),
        )
