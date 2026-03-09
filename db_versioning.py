# db_versioning.py
import logging
import json
from state_types import ContextState

logger = logging.getLogger("DBVersioning")

class PromptVersioningManager:
    """Контроль версий промптов в стиле Git."""
    def __init__(self):
        self.db = {} # Имитация БД

    async def save_state(self, state: ContextState):
        logger.info(f"Сохранение версии состояния для сессии {state.session_id}")
        version_id = f"v{len(state.drafts_history)}"
        self.db[version_id] = state.model_dump_json()
        return version_id

    async def rollback(self, version_id: str) -> ContextState:
        logger.info(f"Откат к версии {version_id}")
        data = self.db.get(version_id)
        if data:
            return ContextState.model_validate_json(data)
        return None
