"""Vendor-neutral LLM Port, Adapter & Env-Driven Router (zero required deps).

Companion code for AI and thinks — "How to Avoid AI Vendor Lock-In: The 2027 Python Stack"
Demonstrates Layer 3 decoupling: application code talks only to `ModelPort`, while
provider selection, OpenAI-compatible base URLs, and fallback order live in config/env.

Run offline demo:
    python3 llm_port.py
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class ChatRequest:
    system: str
    prompt: str
    max_tokens: int = 256
    temperature: float = 0.0


@dataclass(frozen=True)
class ChatResponse:
    provider: str
    model: str
    content: str
    tokens_in: int
    tokens_out: int
    latency_ms: float
    cost_usd: float


class ModelPort(Protocol):
    """Contract every LLM provider adapter must satisfy."""

    provider_name: str
    model_name: str

    def complete(self, req: ChatRequest) -> ChatResponse: ...


class OpenAICompatibleAdapter:
    """Calls any OpenAI-compatible /chat/completions endpoint (vLLM, Ollama, LiteLLM, routers)."""

    def __init__(
        self,
        provider_name: str,
        model_name: str,
        base_url: str,
        api_key_env: str,
        in_per_1m: float = 0.50,
        out_per_1m: float = 1.50,
    ) -> None:
        self.provider_name = provider_name
        self.model_name = model_name
        self.base_url = base_url.rstrip("/")
        self.api_key_env = api_key_env
        self.in_per_1m = in_per_1m
        self.out_per_1m = out_per_1m

    def complete(self, req: ChatRequest) -> ChatResponse:
        api_key = os.getenv(self.api_key_env, "")
        if not api_key:
            raise RuntimeError(f"Missing env var {self.api_key_env} for provider '{self.provider_name}'")
        payload = json.dumps(
            {
                "model": self.model_name,
                "temperature": req.temperature,
                "max_tokens": req.max_tokens,
                "messages": [
                    {"role": "system", "content": req.system},
                    {"role": "user", "content": req.prompt},
                ],
            }
        ).encode("utf-8")
        http_req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            method="POST",
        )
        t0 = time.perf_counter()
        with urllib.request.urlopen(http_req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        latency_ms = (time.perf_counter() - t0) * 1000.0
        usage = data.get("usage", {})
        t_in = int(usage.get("prompt_tokens", 0))
        t_out = int(usage.get("completion_tokens", 0))
        cost = (t_in / 1_000_000) * self.in_per_1m + (t_out / 1_000_000) * self.out_per_1m
        return ChatResponse(
            provider=self.provider_name,
            model=self.model_name,
            content=data["choices"][0]["message"]["content"],
            tokens_in=t_in,
            tokens_out=t_out,
            latency_ms=round(latency_ms, 2),
            cost_usd=round(cost, 6),
        )


class SimulatedAdapter:
    """Deterministic local adapter so tests and CI run without API keys or network."""

    def __init__(
        self,
        provider_name: str,
        model_name: str,
        responses: dict[str, str],
        latency_ms: float = 120.0,
        in_per_1m: float = 0.50,
        out_per_1m: float = 1.50,
        fail_on: str | None = None,
    ) -> None:
        self.provider_name = provider_name
        self.model_name = model_name
        self._responses = responses
        self._latency_ms = latency_ms
        self._in_per_1m = in_per_1m
        self._out_per_1m = out_per_1m
        self._fail_on = fail_on

    def complete(self, req: ChatRequest) -> ChatResponse:
        if self._fail_on and self._fail_on in req.prompt:
            raise TimeoutError(f"Simulated timeout on provider '{self.provider_name}'")
        content = self._responses.get(req.prompt, '{"status": "ok"}')
        t_in = max(1, len(req.system + req.prompt) // 4)
        t_out = max(1, len(content) // 4)
        cost = (t_in / 1_000_000) * self._in_per_1m + (t_out / 1_000_000) * self._out_per_1m
        return ChatResponse(
            provider=self.provider_name,
            model=self.model_name,
            content=content,
            tokens_in=t_in,
            tokens_out=t_out,
            latency_ms=self._latency_ms,
            cost_usd=round(cost, 6),
        )


class ModelRouter:
    """Tries configured adapters in order; app logic stays 100% vendor-blind."""

    def __init__(self, adapters: list[ModelPort]) -> None:
        if not adapters:
            raise ValueError("ModelRouter requires at least one adapter")
        self._adapters = adapters

    def complete(self, req: ChatRequest) -> tuple[ChatResponse, list[str]]:
        errors: list[str] = []
        for adapter in self._adapters:
            try:
                return adapter.complete(req), errors
            except Exception as exc:  # noqa: BLE001 — fallback router catches adapter failures
                errors.append(f"{adapter.provider_name}/{adapter.model_name}: {exc}")
        raise RuntimeError("All providers failed:\n" + "\n".join(errors))


if __name__ == "__main__":
    primary = SimulatedAdapter(
        provider_name="primary-cloud",
        model_name="model-a",
        responses={},
        latency_ms=420.0,
        fail_on="OUTAGE",
    )
    fallback = SimulatedAdapter(
        provider_name="backup-gateway",
        model_name="model-b",
        responses={"OUTAGE: classify billing ticket": '{"category": "billing", "priority": "high"}'},
        latency_ms=260.0,
    )
    router = ModelRouter([primary, fallback])
    res, errs = router.complete(
        ChatRequest(system="Return strict JSON.", prompt="OUTAGE: classify billing ticket")
    )
    print(f"Served by: {res.provider}/{res.model} ({res.latency_ms} ms, ${res.cost_usd:.6f})")
    print(f"Output:    {res.content}")
    print(f"Fallbacks: {len(errs)} -> {errs}")
