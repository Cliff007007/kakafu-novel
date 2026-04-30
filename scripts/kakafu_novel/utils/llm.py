"""LLM API wrapper for kakafu-novel CLI.

Author: 卡卡夫的 AI 探险
"""

import json
import os
import time
from pathlib import Path
from typing import Callable, Optional

import requests

# Skill root directory: scripts/kakafu_novel/utils/llm.py -> parent ^4 -> kakafu-novel/
_SCRIPT_DIR = Path(__file__).resolve().parent.parent  # kakafu_novel/
_SKILL_ROOT = _SCRIPT_DIR.parent.parent                # kakafu-novel/


def _load_env_file():
    """Load .env file from skill root if it exists."""
    env_path = _SKILL_ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


_load_env_file()

# Retry config for network issues
_MAX_RETRIES = 3
_RETRY_DELAY = 2  # seconds


def get_api_config() -> dict:
    """Get API configuration from .env or environment variables."""
    return {
        "base_url": os.environ.get("KAKAFU_API_BASE", ""),
        "api_key": os.environ.get("KAKAFU_API_KEY", ""),
        "model": os.environ.get("KAKAFU_MODEL", ""),
        "temperature": float(os.environ.get("KAKAFU_TEMPERATURE", "0.7")),
        "max_tokens": int(os.environ.get("KAKAFU_MAX_TOKENS", "8192")),
        "timeout": int(os.environ.get("KAKAFU_TIMEOUT", "600")),
    }


def chat_completion(
    config: dict,
    prompt: str,
    on_stream: Optional[Callable[[str, str], None]] = None,
) -> str:
    """Send a chat completion request to the LLM API with retry."""
    base_url = config.get("base_url", "")
    api_key = config.get("api_key", "")
    model = config.get("model", "")
    temperature = config.get("temperature", 0.7)
    max_tokens = config.get("max_tokens", 8192)
    timeout = config.get("timeout", 600)

    if not base_url or not api_key or not model:
        missing = []
        if not base_url:
            missing.append("KAKAFU_API_BASE")
        if not api_key:
            missing.append("KAKAFU_API_KEY")
        if not model:
            missing.append("KAKAFU_MODEL")
        raise ValueError(
            f"API 配置不完整: {'、'.join(missing)} 未设置。"
            "请在技能根目录创建 .env 文件并填写这些信息。"
        )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": bool(on_stream),
    }

    if on_stream:
        return _stream_completion(base_url, headers, payload, timeout, on_stream)

    # Retry loop for non-streaming
    last_err = None
    for attempt in range(_MAX_RETRIES):
        try:
            response = requests.post(
                f"{base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=timeout,
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except (requests.ConnectionError, requests.Timeout, requests.HTTPError) as e:
            last_err = e
            if attempt < _MAX_RETRIES - 1:
                time.sleep(_RETRY_DELAY * (attempt + 1))
    raise last_err


def _stream_completion(
    base_url: str,
    headers: dict,
    payload: dict,
    timeout: int,
    on_stream: Callable[[str, str], None],
) -> str:
    """Handle streaming completion."""
    response = requests.post(
        f"{base_url}/chat/completions",
        headers=headers,
        json=payload,
        stream=True,
        timeout=timeout,
    )
    response.raise_for_status()

    full_content = ""
    for line in response.iter_lines():
        if line:
            line = line.decode("utf-8")
            if line.startswith("data: "):
                data = line[6:]
                if data == "[DONE]":
                    break
                try:
                    parsed = json.loads(data)
                    content = parsed.get("choices", [{}])[0].get("delta", {}).get("content", "")
                    if content:
                        full_content += content
                        on_stream(content, full_content)
                except json.JSONDecodeError:
                    continue

    return full_content


def clean_response(text: str) -> str:
    """Clean AI response - remove markdown formatting."""
    import re

    if not text:
        return ""
    cleaned = re.sub(r"```[\s\S]*?```", "", text)
    cleaned = cleaned.replace("`", "")
    cleaned = cleaned.strip()
    return cleaned
