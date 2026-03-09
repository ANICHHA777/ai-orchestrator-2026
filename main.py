# main.py
import asyncio
import uuid
import logging
from dotenv import load_dotenv

# Импорт контрактов
from state_types import ContextState, PromptDraft

# Импорт Ядра и Роутера
from orchestrator import GraphOrchestrator
from llm_router import LiteLLMClient, LLMRouter

# Импорт Экспертизы и Судей
from moe_agents import CreativeAgent, ArchitectAgent
from judges import StrictEvaluator
from dspy_optimizer import DSPyOptimizer
from red_teaming import AdversaryAgent

# Настройка логирования
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("AI_Orchestrator")

async def main():
    load_dotenv()
    logger.info("Инициализация системы Мультиагентного Оркестратора (2026.1)...")

    # 1. Инициализация базовых клиентов
    llm_client = LiteLLMClient() 
    llm_router = LLMRouter(llm_client)

    # 2. Инициализация Оркестратора
    orchestrator = GraphOrchestrator()

    # 3. Инициализация Агентов
    creative_agent = CreativeAgent()
    architect_agent = ArchitectAgent()
    evaluator = StrictEvaluator(llm_router)
    optimizer = DSPyOptimizer()

    # 4. Настройка узлов графа
    async def node_router(state: ContextState) -> ContextState:
        logger.info(f"[Router] Анализ: {state.original_request}")
        state.routing_target = "generator"
        return state

    async def node_generator(state: ContextState) -> ContextState:
        state = await architect_agent.process(state)
        state.routing_target = "evaluator"
        return state

    async def node_evaluator(state: ContextState) -> ContextState:
        state = await evaluator.evaluate(state)
        last_draft = state.drafts_history[-1]
        
        if last_draft.approved:
            logger.info("Промпт ОДОБРЕН!")
            state.routing_target = "end"
        else:
            logger.warning("Промпт ЗАБРАКОВАН. Оптимизация...")
            state.routing_target = "optimizer"
        return state

    async def node_optimizer(state: ContextState) -> ContextState:
        state = await optimizer.optimize_prompt(state)
        state.routing_target = "generator"
        return state

    # Регистрация узлов
    orchestrator.register_node("router", node_router)
    orchestrator.register_node("generator", node_generator)
    orchestrator.register_node("evaluator", node_evaluator)
    orchestrator.register_node("optimizer", node_optimizer)

    # 5. Запуск тестовой сессии
    initial_state = ContextState(
        session_id=str(uuid.uuid4()),
        original_request="Создай промпт для расчета музыкальной гармонии через Фибоначчи.",
        routing_target="router"
    )

    logger.info("--- СТАРТ СЕССИИ ---")
    final_state = await orchestrator.run(initial_state)
    logger.info("--- СЕССИЯ ЗАВЕРШЕНА ---")
    
    if final_state.drafts_history:
        best = final_state.drafts_history[-1]
        print(f"\nФинальный результат (S_final: {best.metrics.final_score if best.metrics else 'N/A'}):")
        print(f"ID: {best.id}")
        print(f"Итерация: {best.iteration}")

if __name__ == "__main__":
    asyncio.run(main())
