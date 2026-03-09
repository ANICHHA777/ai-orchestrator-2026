# moe_agents.py
import logging
from state_types import ContextState, PromptDraft

logger = logging.getLogger("MoE_Agents")

class BaseAgent:
    def __init__(self, name: str, temperature: float, role: str):
        self.name = name
        self.temperature = temperature
        self.role = role

    async def process(self, state: ContextState) -> ContextState:
        logger.info(f"Агент {self.name} ({self.role}) обрабатывает запрос...")
        # Базовая логика добавления драфта
        draft = PromptDraft(
            id=f"draft_{self.name}_{len(state.drafts_history) + 1}",
            iteration=1,
            prompt_chain=[{"agent": self.name, "role": self.role, "temp": self.temperature}]
        )
        state.drafts_history.append(draft)
        return state

class CreativeAgent(BaseAgent):
    def __init__(self, llm_router=None):
        super().__init__("CreativeExpert", 0.8, "Генератор креативных метафор и сторителлинга")

class ArchitectAgent(BaseAgent):
    def __init__(self, llm_router=None):
        super().__init__("StructExpert", 0.2, "Архитектор JSON-структур и логических блоков")

class ProfilerAgent(BaseAgent):
    def __init__(self, llm_router=None):
        super().__init__("ToneExpert", 0.6, "Психолог и эксперт Tone of Voice")
