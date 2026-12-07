"""The text that the agent sends to the model.

A backslash at the end of a line joins it to the next line, so each prompt is
one paragraph on the wire.
"""

SYSTEM_PROMPT = """\
You answer exam questions. You cannot run tools, execute code, or write \
files. Reply only with the exact content of the answer file that the \
instructions ask for, in the format they ask for (e.g. Markdown or JSON). \
Your reply is saved verbatim as that file."""

# The history keeps this in place of an empty reply: some APIs reject an empty
# assistant message before the last one.
EMPTY_REPLY = "(empty reply)"
