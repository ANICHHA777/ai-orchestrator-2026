# llm_router.py
from __future__ import annotations
import asyncio
import json
import logging
from typing import Any, Dict, Optional, List
from pydantic import BaseModel, Field
from state_types import PromptDraft, RoutingDecision

logger = logging.getLogger("LLMRouter")

class LLMRouterResponse(BaseModel):
    ok: bool
    destination: str
    result: Dict[str, Any]
    summary: Optional[str] = ""
    score: float = 0.0

class LiteLLMClient:
    """Адаптер к LiteLLM API с поддержкой mock-режима."""
    def __init__(self, model: str = "gpt-4o-2026", endpoint: Optional[str] = None, api_key: Optional[str] = None):
        self.model = model
        self.endpoint = endpoint
        self.api_key = api_key

    async def generate(self, messages: List[Dict[str, Any]], temperature: float = 0.0, response_format: Optional[Any] = None) -> Dict[str, Any]:
        """Асинхронный вызов LLM. В режиме mock возвращает эталонный JSON."""
        if not self.endpoint and not self.api_key:
            # Mock-режим для Stage 1
            await asyncio.sleep(0.5) 
            return {
                "ok": True,
                "destination": "MockAgent",
                "result": {"text": "Это мок-ответ от LiteLLMClient"},
                "summary": "Mock output generated",
                "score": 0.85
            }
        
        # Здесь была бы реальная интеграция с litellm.completion(..., response_format=response_format)
        # Для автономности оставим заглушку, готовую к боевому подключению
        return {"error": "API keys not configured"}

class LLMRouter:
    """Семантический роутер на базе Structured Outputs."""
    def __init__(self, llm_client: Optional[LiteLLMClient] = None):
        self.llm = llm_client or LiteLLMClient()
        self._cache: Dict[str, Any] = {}

    async def call_agent(self, destination: str, prompt: PromptDraft, routing: RoutingDecision) -> Dict[str, Any]:
        """Вызов агента с валидацией выхода через Pydantic."""
        
        # Кэширование контекста (Context Caching 2026)
        cache_key = f"{destination}:{prompt.id}:{prompt.iteration}"
        if cache_key in self._cache:
            logger.info(f"Использование кэша для {cache_key}")
            return self._cache[cache_key]

        messages = [
            {"role": "system", "content": "You are an AI Orchestration Router. Return ONLY JSON according to the schema."},
            {"role": "user", "content": f"Target: {destination}\nDraft: {prompt.model_dump_json()}\nRouting: {routing.model_dump_json()}"}
        ]

        # Вызов с принудительным форматом (Structured Output)
        raw_data = await self.llm.generate(messages, temperature=0.0, response_format=LLMRouterResponse)
        
        try:
            validated = LLMRouterResponse(**raw_data)
        except Exception as e:
            logger.error(f"Ошибка валидации ответа LLM: {e}")
            validated = LLMRouterResponse(ok=False, destination=destination, result={"error": "format_violation"}, score=0.0)

        self._cache[cache_key] = validated.model_dump()
        return self._cache[cache_key]
