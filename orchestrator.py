# orchestrator.py
import asyncio
import logging
from typing import Callable, Dict
from state_types import ContextState

logger = logging.getLogger("Orchestrator")

class GraphOrchestrator:
    """Асинхронный State-Machine Оркестратор уровня 2026 года."""
    def __init__(self, max_iterations: int = 3):
        self.nodes: Dict[str, Callable] = {}
        self.max_iterations = max_iterations

    def register_node(self, name: str, func: Callable):
        """Регистрация узлов графа (Агенты, Судьи, Рои)."""
        self.nodes[name] = func
        logger.info(f"Узел '{name}' зарегистрирован.")

    async def run(self, state: ContextState) -> ContextState:
        """Основной цикл исполнения графа с передачей State."""
        logger.info(f"Старт сессии: {state.session_id}")
        
        while state.routing_target != "end":
            current_node_name = state.routing_target
            current_node_func = self.nodes.get(current_node_name)
            
            if not current_node_func:
                logger.error(f"Критическая ошибка: Узел '{current_node_name}' не найден!")
                raise ValueError(f"Узел {current_node_name} не найден в графе.")
            
            # Stop-Loss: ограничение циклов генерации
            if len(state.drafts_history) >= self.max_iterations and current_node_name == "generator":
                logger.warning("[Guardrail] Превышен лимит итераций. Принудительное завершение.")
                state.routing_target = "end"
                break
                
            logger.info(f"Исполнение узла: {current_node_name}")
            # Переход к следующему состоянию (Handoff паттерн)
            state = await current_node_func(state)
            
        logger.info(f"Сессия {state.session_id} завершена успешно.")
        return state
