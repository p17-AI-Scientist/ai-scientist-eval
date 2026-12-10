"""The model connection, the LiteLLM client and the token usage of calls."""

from dataclasses import dataclass

from harbor.agents.agent_auth_resolution import ModelConnectionSpec, ProviderAccess
from harbor.llms.lite_llm import LiteLLM
from harbor.llms.litellm_config import (
    LITELLM_BASE_URL_OVERRIDES,
    litellm_api_base,
    litellm_credential_kwargs,
)
from harbor.models.model_api_format import ModelApiFormat

# Same connection handling as Terminus-2, so the agent fields of configs/*.yaml
# (base_url, model_api_key_name, model_api_format) work unchanged.
MODEL_CONNECTION = ModelConnectionSpec(
    base_url_destination_names={"default": None},
    base_url_overrides=LITELLM_BASE_URL_OVERRIDES,
    agent_provider_access=ProviderAccess(
        api_key_candidate_names=["OPENAI_API_KEY", "ANTHROPIC_API_KEY"],
        base_url_candidate_names=["OPENAI_BASE_URL", "OPENAI_API_BASE"],
    ),
    supported_api_formats=[
        ModelApiFormat.OPENAI_CHAT_COMPLETIONS,
        ModelApiFormat.OPENAI_RESPONSES,
        ModelApiFormat.ANTHROPIC_MESSAGES,
    ],
)


def uses_responses_api(connection) -> bool:
    return connection.model_api_format == ModelApiFormat.OPENAI_RESPONSES


def build_llm(
    *,
    model_name: str | None,
    connection,
    api_format: ModelApiFormat | None,
    skip_model_parsing: bool,
    extra_env: dict[str, str] | None,
    temperature: float | None,
    reasoning_effort: str | None,
    llm_kwargs: dict | None,
    strip_provider_prefix: bool,
) -> LiteLLM:
    """The LiteLLM client for one model.

    With `api_format` set and `strip_provider_prefix` on, the first segment of
    `model_name` (the provider) is dropped: the rest is the exact wire model ID.
    """
    if not model_name:
        raise ValueError("multistep-llm needs model_name")
    kwargs = dict(llm_kwargs or {})
    if temperature is not None:
        kwargs["temperature"] = temperature
    if api_format:
        if strip_provider_prefix and "/" in model_name:
            model_name = model_name.split("/", 1)[1]
            skip_model_parsing = True
        kwargs["model_api_format"] = api_format
        kwargs["skip_model_parsing"] = skip_model_parsing
    kwargs.update(
        litellm_credential_kwargs(connection, explicit_env=extra_env, model_kwargs=llm_kwargs)
    )
    return LiteLLM(
        model_name=model_name,
        api_base=litellm_api_base(connection, model_api_format=api_format),
        reasoning_effort=reasoning_effort,
        use_responses_api=uses_responses_api(connection),
        **kwargs,
    )


@dataclass(frozen=True)
class Usage:
    """The token usage and cost of one or more model calls."""

    prompt_tokens: int
    completion_tokens: int
    cache_tokens: int
    cost_usd: float


def total_usage(responses: list) -> Usage | None:
    """The sum of the usage of `responses`; None if no response has usage.

    A response without usage (`usage` is None) adds nothing.
    """
    usages = [r.usage for r in responses if r.usage is not None]
    if not usages:
        return None
    return Usage(
        prompt_tokens=sum(u.prompt_tokens or 0 for u in usages),
        completion_tokens=sum(u.completion_tokens or 0 for u in usages),
        cache_tokens=sum(u.cache_tokens or 0 for u in usages),
        cost_usd=sum(u.cost_usd or 0.0 for u in usages),
    )
