"""Pure functions on instructions and chat messages. No file or sandbox I/O.

A message content is a string (text only) or a list of parts. messages.json
keeps the sandbox path of each image as the URL of its image_url part.
to_wire() puts the image data in place of the paths before the call.
"""

import base64
import copy
import json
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
# A fenced code block anywhere in a reply; the group is its content.
ANY_FENCE_RE = re.compile(r"```[\w-]*\r?\n(.*?)\r?\n```", re.DOTALL)
# A ```json code block in an instruction: the shape of the JSON answer.
JSON_SHAPE_RE = re.compile(r"```json[ \t]*\r?\n(.*?)\r?\n```", re.DOTALL)
# The answer file when the options and the instruction give none.
DEFAULT_ANSWER_PATH = "/app/answer.md"
# The heading of the submission section of an instruction, e.g. "## How to submit".
SUBMIT_HEADING_RE = re.compile(r"^#+ How to submit[ \t]*$", re.MULTILINE)

# The labels of the two sections of a single-turn prompt (see single_turn_content).
EARLIER_HEADING = (
    "# Earlier parts of this problem\n\n"
    "These parts come before the one you answer now, and they hold the problem "
    "context. They are here so that you can read them. Do not answer them again."
)
CURRENT_HEADING = "# The part to answer now"


# --- Instruction -------------------------------------------------------------


def find_answer_path(instruction: str) -> str | None:
    """Return the last `/app/...` path in the instruction, if any."""
    matches = ANSWER_PATH_RE.findall(instruction)
    return matches[-1] if matches else None


def find_image_paths(instruction: str) -> list[str]:
    """Return the `/app/...` image paths in the instruction, in order, once each."""
    return list(dict.fromkeys(IMAGE_PATH_RE.findall(instruction)))


def find_json_shape(instruction: str) -> str | None:
    """The JSON shape that the instruction asks for, or None if it shows none.

    The shape is the stripped content of the last ```json code block, e.g.
    `{"selected": ["<label>"]}`; it can have placeholders, so it need not parse.
    An empty block counts as no shape.
    """
    blocks = JSON_SHAPE_RE.findall(instruction)
    return (blocks[-1].strip() or None) if blocks else None


def question_only(instruction: str) -> str:
    """The instruction without its submission section: the text before "## How to submit".

    An earlier part of a problem goes into the prompt for its context, not to be
    answered again, so its submission section would name the wrong answer file.
    Returns the whole instruction, stripped, when it has no such heading.
    """
    match = SUBMIT_HEADING_RE.search(instruction)
    if match:
        return instruction[: match.start()].strip()
    # No heading: drop the trailing paragraphs that name the answer file of the
    # step, so that an instruction of another shape loses its path as well.
    path = find_answer_path(instruction)
    if path is None or IMAGE_PATH_RE.fullmatch(f"`{path}`"):
        return instruction.strip()
    paragraphs = instruction.split("\n\n")
    while paragraphs and path in paragraphs[-1]:
        paragraphs.pop()
    return "\n\n".join(paragraphs).strip()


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


def single_turn_content(history: list[dict], instruction: str, image_paths: list[str]) -> Content:
    """One user content that holds the earlier parts of the problem and the current one.

    The bare model gets one turn: no chat history, so the earlier parts travel
    inside this single message. Each earlier part is its user message without
    the submission section (see question_only), followed by its images; the
    current `instruction` comes last, in full, with its images.

    The replies of the model are left out on purpose. They are state that the
    agent would have to carry for the model, which is what a harness does.

    The result is a plain string when no part has an image, and a list of
    content parts otherwise. Consecutive text parts are joined, because some
    APIs expect few parts.
    """
    pieces: list[dict] = []

    def add_text(text: str) -> None:
        if not text:
            return
        if pieces and pieces[-1]["type"] == "text":
            pieces[-1] = {"type": "text", "text": pieces[-1]["text"] + "\n\n" + text}
        else:
            pieces.append({"type": "text", "text": text})

    earlier = [message for message in history if message["role"] == "user"]
    if earlier:
        add_text(EARLIER_HEADING)
        for message in earlier:
            add_text(question_only(content_text(message["content"])))
            pieces.extend(image_parts(message["content"]))
        add_text(CURRENT_HEADING)
    add_text(instruction)
    pieces.extend({"type": "image_url", "image_url": {"url": path}} for path in image_paths)

    if all(piece["type"] == "text" for piece in pieces):
        return "\n\n".join(piece["text"] for piece in pieces)
    return pieces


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
    """The text of the answer file for the model reply `content`.

    The result has no leading or trailing whitespace except one final "\\n".
    - `.md` target: the reply, unchanged.
    - `.json` target: the JSON in the reply (see find_json). If no JSON
      parses, the same result as for other targets.
    - Other targets: the content of the code fence if the reply is exactly
      one fence, else the reply unchanged.
    """
    text = content.strip()
    if target.suffix == ".json":
        found = find_json(text)
        if found is not None:
            return found + "\n"
    if target.suffix != ".md":
        match = FENCED_RE.match(text)
        if match:
            text = match.group(1).strip()
    return text + "\n"


def lacks_json(content: str, target: PurePosixPath) -> bool:
    """True if `target` is a `.json` file and the reply `content` has no JSON."""
    return target.suffix == ".json" and find_json(content.strip()) is None


def find_json(text: str) -> str | None:
    """The JSON answer in a model reply, or None if no candidate parses.

    Models often explain their answer first and put the JSON in a code fence
    at the end, although the prompt asks for the JSON only. The first of
    these candidates that parses is the result:
    1. the whole `text`;
    2. the content of a code fence, last fence first;
    3. a JSON object `{...}` in the prose, last object first. An object
       inside another object is never a separate candidate.

    The result is a substring of `text`, stripped, not reformatted.
    Takes O(n^2) time for n characters in the worst case (many "{" that
    do not start JSON, e.g. LaTeX); replies have some thousand characters.
    """
    if _parses(text):
        return text
    for block in reversed(ANY_FENCE_RE.findall(text)):
        if _parses(block.strip()):
            return block.strip()
    return _last_object(text)


def _parses(text: str) -> bool:
    try:
        json.loads(text)
    except json.JSONDecodeError:
        return False
    return True


def _last_object(text: str) -> str | None:
    """The last top-level JSON object in `text`, or None."""
    decoder = json.JSONDecoder()
    last = None
    start = text.find("{")
    while start != -1:
        try:
            value, end = decoder.raw_decode(text, start)
        except json.JSONDecodeError:
            start = text.find("{", start + 1)
            continue
        if isinstance(value, dict):
            last = text[start:end]
        # Continue after the end of the decoded value, so the objects inside
        # it are never candidates: the outermost object wins.
        start = text.find("{", end)
    return last
