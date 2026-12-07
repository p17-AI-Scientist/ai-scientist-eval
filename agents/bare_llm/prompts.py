"""The text that the agent sends to the model.

A backslash at the end of a line joins it to the next line, so each prompt is
one paragraph on the wire.
"""

SYSTEM_PROMPT = """\
You answer exam questions. You cannot run tools, execute code, or write \
files. Reply only with the exact content of the answer file that the \
instructions ask for, in the format they ask for (e.g. Markdown or JSON). \
Your reply is saved verbatim as that file."""

# The follow-up message when the reply for a `.json` answer file has no JSON
# (see BareLLMOptions.json_followup).
JSON_FOLLOWUP = """\
Your reply has no valid JSON. Reply only with the JSON object that the \
instructions ask for, with no other text."""


def json_followup_prompt(shape: str | None) -> str:
    """The follow-up message; it quotes `shape`, the JSON shape of the instruction.

    With the shape, the model only fills in a template. Without it (None), the
    model answered a follow-up with prose again in a test run.
    """
    if shape is None:
        return JSON_FOLLOWUP
    return f"{JSON_FOLLOWUP} Use this shape:\n\n```json\n{shape}\n```"


# The history keeps this in place of an empty reply: some APIs reject an empty
# assistant message before the last one.
EMPTY_REPLY = "(empty reply)"
