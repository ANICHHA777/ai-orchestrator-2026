# judges.py
import asyncio
import math
import logging
from typing import Optional
from state_types import PromptDraft, ContextState, PromptMetrics

logger = logging.getLogger("StrictEvaluator")

class StrictEvaluator:
    """Беспристрастный судья (Temp 0.0) для оценки промптов по схеме S_final."""
    def __init__(self, llm_router, weights: Optional[dict] = None):
        self.router = llm_router
        self.weights = weights or {"w1": 0.5, "w2": 0.3, "w3": 0.2, "lambda": 0.05}

    async def evaluate(self, state: ContextState) -> ContextState:
        """Оценка последнего драфта в истории."""
        if not state.drafts_history:
            return state
            
        last_draft = state.drafts_history[-1]
        logger.info(f"Оценка драфта {last_draft.id} (итерация {last_draft.iteration})")
        
        # Симулируем вызов LLM для получения метрик (в реальности через router.call_agent)
        # Для Stage 1-2 используем логику на базе mock-данных
        metrics_data = {
            "task_fulfillment": 0.9,
            "rag_accuracy": 0.85,
            "hallucination_penalty": 0.1,
            "latency_ms": 1200
        }
        
        # Математическая формула S_final (2026 Edition)
        # S = (w1*E_task + w2*E_rag) - (w3*P_hal + lambda*ln(T_latency))
        e_task = metrics_data["task_fulfillment"]
        e_rag = metrics_data["rag_accuracy"]
        p_hal = metrics_data["hallucination_penalty"]
        t_lat = metrics_data["latency_ms"]
        
        w1, w2, w3 = self.weights["w1"], self.weights["w2"], self.weights["w3"]
        lam = self.weights["lambda"]
        
        s_final = (w1 * e_task + w2 * e_rag) - (w3 * p_hal + lam * math.log(t_lat))
        
        metrics = PromptMetrics(
            task_fulfillment=e_task,
            rag_accuracy=e_rag,
            hallucination_penalty=p_hal,
            latency_ms=t_lat,
            final_score=round(max(0.0, min(1.0, s_final)), 3)
        )
        
        last_draft.metrics = metrics
        # Если скор выше 0.85 — промпт одобрен
        if metrics.final_score >= 0.85:
            last_draft.approved = True
            
        logger.info(f"Результат оценки: S_final = {metrics.final_score}")
        return state
