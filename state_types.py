# state_types.py
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class PromptMetrics(BaseModel):
    task_fulfillment: float = Field(ge=0.0, le=1.0, description="Полнота выполнения задачи")
    rag_accuracy: float = Field(ge=0.0, le=1.0, description="Точность GraphRAG")
    hallucination_penalty: float = Field(ge=0.0, le=1.0, description="Штраф за галлюцинации")
    latency_ms: int = Field(default=0, description="Задержка генерации в мс")
    final_score: float = Field(default=0.0, description="Итоговый скор S_final")

class PromptDraft(BaseModel):
    id: str = Field(..., description="Уникальный ID промпта")
    iteration: int = Field(default=1, description="Текущая итерация (max: 3)")
    prompt_chain: List[Dict[str, Any]] = Field(default_factory=list, description="Структурированные блоки промпта")
    metrics: Optional[PromptMetrics] = None
    approved: bool = Field(default=False, description="Одобрен ли промпт судьями")

class ContextState(BaseModel):
    session_id: str = Field(..., description="ID сессии")
    original_request: str = Field(..., description="Оригинальный запрос пользователя")
    routing_target: str = Field(default="router", description="Текущий узел графа")
    drafts_history: List[PromptDraft] = Field(default_factory=list, description="История драфтов")
    memory_kv: Dict[str, Any] = Field(default_factory=dict, description="Гибридная память (RAG/MCP)")

class SwarmResponse(BaseModel):
    ok: bool = Field(..., description="Успех операции")
    destination: str = Field(..., description="Целевой агент/рой")
    result: Dict[str, Any] = Field(..., description="Результат выполнения")
    summary: Optional[str] = Field(default="", description="Краткая выжимка ответа")
    score: float = Field(default=0.0, description="Оценка решения")

class RoutingDecision(BaseModel):
    destination: str = Field(..., description="Название целевого агента/роя")
    tasks: List[str] = Field(..., description="Декомпозиция задач")
    context: Dict[str, Any] = Field(..., description="Контекст запроса")
    summary: str = Field(..., description="Резюме решения по роутингу")
