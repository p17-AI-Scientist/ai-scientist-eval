"""Pure functions on instructions and chat messages. No file or sandbox I/O.

A message content is a string (text only) or a list of parts. messages.json
keeps the sandbox path of each image as the URL of its image_url part.
to_wire() puts the image data in place of the paths before the call.
"""

import base64
import copy
import mimetypes
import re
from collections.abc import Callable
from pathlib import PurePosixPath

Content = str | list[dict]

# A sandbox path in backticks. The last one in an instruction is the answer
# file of the step, e.g. `/app/answers/A.json`.
ANSWER_PATH_RE = re.compile(r"`(/app/[^`\s]+)`")
# A sandbox path of an image in backticks, e.g. `/app/images/step-10-1.png`.
IMAGE_PATH_RE = re.compile(r"`(/app/[^`\s]+\.(?:png|jpe?g|gif|webp))`", re.IGNORECASE)
# A reply that is one fenced code block, e.g. ```json\n{...}\n```.
FENCED_RE = re.compile(r"\A```[\w-]*\n(.*?)\n```\Z", re.DOTALL)
# The answer file when the options and the instruction give none.
DEFAULT_ANSWER_PATH = "/app/answer.md"


# --- Instruction -------------------------------------------------------------


def find_answer_path(instruction: str) -> str | None:
    """Return the last `/app/...` path in the instruction, if any."""
    matches = ANSWER_PATH_RE.findall(instruction)
    return matches[-1] if matches else None


def find_image_paths(instruction: str) -> list[str]:
    """Return the `/app/...` image paths in the instruction, in order, once each."""
    return list(dict.fromkeys(IMAGE_PATH_RE.findall(instruction)))


def answer_target(instruction: str, override: str | None) -> PurePosixPath:
    """The sandbox path of the answer file: the option, the instruction, or the default."""
    return PurePosixPath(override or find_answer_path(instruction) or DEFAULT_ANSWER_PATH)


# --- Message content ---------------------------------------------------------


def user_content(instruction: str, image_paths: list[str]) -> Content:
    """The content of the user message, as messages.json keeps it.

    Text only: the instruction. With images: a text part, then one image_url part
    for each image, with its sandbox path as the URL.
    """
    if not image_paths:
        return instruction
    return [
        {"type": "text", "text": instruction},
        *({"type": "image_url", "image_url": {"url": path}} for path in image_paths),
    ]


def image_parts(content: Content) -> list[dict]:
    """The image_url parts of a message content."""
    if isinstance(content, str):
        return []
    return [part for part in content if part.get("type") == "image_url"]


def image_paths_in(messages: list[dict]) -> list[str]:
    """The sandbox paths of all images in the messages."""
    return [
        part["image_url"]["url"] for message in messages for part in image_parts(message["content"])
    ]


def content_text(content: Content) -> str:
    """The text of a message content, without its images."""
    if isinstance(content, str):
        return content
    return "\n".join(part["text"] for part in content if part.get("type") == "text")


def image_media_type(path: str) -> str:
    media_type, _ = mimetypes.guess_type(path)
    return media_type or "image/png"


def to_wire(
    messages: list[dict], read_image: Callable[[str], bytes], responses_api: bool
) -> list[dict]:
    """A copy of the messages with the image data in place of the sandbox paths.

    `read_image` gives the bytes of a sandbox image. For the Responses API, the
    parts get its types (input_text, input_image).
    """
    wire = copy.deepcopy(messages)
    for message in wire:
        content = message["content"]
        if isinstance(content, str):
            continue
        parts = []
        for part in content:
            if part.get("type") == "image_url":
                path = part["image_url"]["url"]
                data = base64.b64encode(read_image(path)).decode("ascii")
                url = f"data:{image_media_type(path)};base64,{data}"
                part = (
                    {"type": "input_image", "image_url": url}
                    if responses_api
                    else {"type": "image_url", "image_url": {"url": url}}
                )
            elif part.get("type") == "text" and responses_api:
                part = {"type": "input_text", "text": part["text"]}
            parts.append(part)
        message["content"] = parts
    return wire


# --- Reply -------------------------------------------------------------------


def clean_reply(content: str, target: PurePosixPath) -> str:
    """Trim whitespace; for non-Markdown files, unwrap a single code fence."""
    text = content.strip()
    if target.suffix != ".md":
        match = FENCED_RE.match(text)
        if match:
            text = match.group(1).strip()
    return text + "\n"
