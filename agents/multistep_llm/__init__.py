"""Multistep LLM: one LLM call per step, no tools.

The agent sends each step's instruction to the model once and writes the reply
to the answer file in the sandbox. It does not run commands for the model.

A task with several steps does not repeat the earlier steps in each instruction.
So the agent keeps the message history in messages.json in its log folder and
sends it again with each later step (Harbor calls resume() for those steps).

An instruction can refer to figures in the sandbox, e.g.
"Figures: `/app/images/step-10-1.png`". The agent copies each figure to the
images/ folder of its log folder and sends it with the instruction as an image.
messages.json keeps only the sandbox path of each image; the agent adds the image
data again at each call.

Files:
    prompts.py     the text that the agent sends to the model
    agent.py       MultistepLLMAgent: options and the steps of one answer
    llm.py         the model connection and the LiteLLM client
    messages.py    pure functions on instructions and chat messages
    logs.py        StepLog: the files in the agent log folder
    sandbox.py     the I/O with the sandbox
    trajectory.py  the ATIF trajectory of a step
"""

from .agent import MultistepLLMAgent, MultistepLLMOptions
from .messages import find_answer_path, find_image_paths

__all__ = ["MultistepLLMAgent", "MultistepLLMOptions", "find_answer_path", "find_image_paths"]
