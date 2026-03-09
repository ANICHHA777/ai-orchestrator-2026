# rag_manager.py
import logging
from typing import Any, Dict
from mcp_servers import MCPService

logger = logging.getLogger("RAGManager")

class RAGManager:
    """Менеджер гибридной памяти и поисковой выдачи."""
    def __init__(self, mcp_service: MCPService):
        self.mcp = mcp_service
        self._cache = {}

    async def get_context(self, agent_id: str, query: str) -> str:
        logger.info(f"RAG запрос от {agent_id}: {query}")
        # Логика изоляции данных: каждый агент видит только свое
        if "Creative" in agent_id:
            node = "psychology"
        elif "Struct" in agent_id:
            node = "music_theory"
        else:
            return "НЕТ_ДАННЫХ"
            
        context = await self.mcp.query(node)
        return context
