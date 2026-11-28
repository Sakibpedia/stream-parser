"""Parse server-sent events from streaming LLM responses. No dependencies."""

from __future__ import annotations

import json
from typing import Iterable

__version__ = "0.1.0"
DONE = "[DONE]"


def parse_sse(lines: Iterable[str]) -> list[dict]:
    """Turn SSE lines into JSON payloads, stopping at ``[DONE]``."""
    events = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith(":"):
            continue
        if not line.startswith("data:"):
            continue
        payload = line[5:].strip()
        if payload == DONE:
            break
        if not payload:
            continue
        events.append(json.loads(payload))
    return events


def content_of(event: dict) -> str:
    try:
        return event["choices"][0]["delta"].get("content") or ""
    except (KeyError, IndexError, AttributeError, TypeError):
        return ""


def accumulate(events: Iterable[dict]) -> str:
    return "".join(content_of(event) for event in events)


def from_text(text: str) -> str:
    """Convenience: raw SSE body → concatenated assistant text."""
    return accumulate(parse_sse(text.splitlines()))
