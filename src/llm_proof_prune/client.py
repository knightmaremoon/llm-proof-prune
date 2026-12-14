"""Minimal OpenAI-compatible client for local/remote LLM pruning calls."""

from __future__ import annotations

import os
from dataclasses import dataclass

from openai import OpenAI

DEFAULT_BASE_URL = "http://127.0.0.1:8080/v1"
DEFAULT_MODEL = "MiniCPM5-15B-A2.5B"
DEFAULT_API_KEY = "local"


@dataclass(frozen=True)
class LLMConfig:
    """Connection settings for an OpenAI-compatible LLM endpoint."""

    base_url: str = DEFAULT_BASE_URL
    model: str = DEFAULT_MODEL
    api_key: str = DEFAULT_API_KEY

    @classmethod
    def from_env(cls) -> "LLMConfig":
        """Load connection settings from environment variables."""
        return cls(
            base_url=os.getenv("LLM_BASE_URL", DEFAULT_BASE_URL),
            model=os.getenv("LLM_MODEL", DEFAULT_MODEL),
            api_key=os.getenv("LLM_API_KEY", DEFAULT_API_KEY),
        )


def create_client(config: LLMConfig | None = None) -> OpenAI:
    """Create an OpenAI SDK client pointing at the configured endpoint."""
    cfg = config or LLMConfig.from_env()
    return OpenAI(base_url=cfg.base_url, api_key=cfg.api_key)


def chat_once(
    prompt: str,
    *,
    system_prompt: str | None = None,
    config: LLMConfig | None = None,
    temperature: float = 0.2,
    max_tokens: int = 512,
) -> str:
    """Send a single-turn prompt and return the assistant text content."""
    cfg = config or LLMConfig.from_env()
    client = create_client(cfg)
    messages: list[dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    resp = client.chat.completions.create(
        model=cfg.model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content or ""


if __name__ == "__main__":
    sample_prompt = (
        "你在辅助一个定理证明树搜索器。目标：证明 n^3 - n 能被 6 整除。\n"
        "候选分支：\n"
        "A: 因式分解为 (n-1)n(n+1)\n"
        "B: 展开 (n+1)^3 并尝试用积分估计\n"
        "请只输出 JSON：{\"keep\": [...], \"prune\": [...], \"reason\": \"一句话理由\"}"
    )
    print(chat_once(sample_prompt))
