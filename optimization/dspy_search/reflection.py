"""The reflection model, on the agent's endpoint.

The reflection prompts contain the agent's messages, which contain exam
content. Thus DSPy must not write them to its disk cache (~/.dspy_cache), and
the model must be on the same endpoint as the agent (BLUE_DOC section 8).
"""

import dspy


def disable_dspy_cache() -> None:
    dspy.configure_cache(enable_disk_cache=False, enable_memory_cache=False)


def reflection_lm(model_id: str, base_url: str, api_key: str, max_tokens: int) -> dspy.LM:
    return dspy.LM(
        f"openai/{model_id}",
        api_base=base_url,
        api_key=api_key,
        engine="litellm",
        cache=False,
        temperature=1.0,
        max_tokens=max_tokens,
    )
