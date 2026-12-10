"""The I/O with the sandbox: the log folder, the images, the answer file."""

import shlex
from pathlib import Path, PurePosixPath

from harbor.environments.base import BaseEnvironment

from .logs import StepLog


async def sync_logs(environment: BaseEnvironment, logs_dir: Path, sandbox_dir: PurePosixPath) -> None:
    """Make the sandbox log folder a copy of the host log folder.

    Without a bind mount, Harbor copies the sandbox log folder over the host
    log folder after each step. On a resumed step the sandbox still holds the
    logs of step 1, so the copy would replace messages.json with the old one.
    """
    if environment.is_path_mounted(sandbox_dir, logs_dir):
        return
    folder = shlex.quote(sandbox_dir.as_posix())
    result = await environment.exec(
        command=f"mkdir -p {folder} && find {folder} -mindepth 1 -delete", user="root"
    )
    if result.return_code != 0:
        raise RuntimeError(f"multistep-llm cannot empty {folder}: {result.stderr}")
    await environment.upload_dir(source_dir=logs_dir, target_dir=sandbox_dir.as_posix())


async def fetch_images(environment: BaseEnvironment, paths: list[str], log: StepLog) -> None:
    """Copy the images from the sandbox to the log folder, if not there yet."""
    for path in paths:
        local = log.image_copy(path)
        if local.exists():
            continue
        local.parent.mkdir(parents=True, exist_ok=True)
        try:
            await environment.download_file(source_path=path, target_path=local)
        except Exception as error:
            raise RuntimeError(f"multistep-llm cannot read image {path}: {error}") from error
        if not local.is_file() or local.stat().st_size == 0:
            local.unlink(missing_ok=True)
            raise RuntimeError(f"multistep-llm cannot read image {path}: no data")


async def upload_answer(environment: BaseEnvironment, local: Path, target: PurePosixPath) -> None:
    await environment.exec(command=f"mkdir -p {shlex.quote(str(target.parent))}")
    await environment.upload_file(source_path=local, target_path=str(target))
