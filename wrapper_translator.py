# wrapper_translator.py
import logging
from typing import Dict, Any
from pydantic import BaseModel
from state_types import SwarmResponse

logger = logging.getLogger("WrapperTranslator")

class ExternalSanitizedData(BaseModel):
    data: Dict[str, Any]
    original_text: str
    status: str # "SUCCESS", "FAILED"

class WrapperTranslator:
    """Санитайзер ('Обертка') для очистки ответов внешних агентов (GenSpark)."""
    def __init__(self, llm_router=None):
        self.router = llm_router

    async def sanitize(self, raw_text: str) -> Dict[str, Any]:
        logger.info("Очистка внешнего ответа (GenSpark Sanitizer)...")
        # В реальности здесь вызов gpt-4o-mini для извлечения JSON
        # Имитируем успешную очистку
        sanitized = ExternalSanitizedData(
            data={"extracted_fact": "Result from external agent"},
            original_text=raw_text,
            status="SUCCESS"
        )
        logger.info("Ответ успешно очищен и структурирован.")
        return sanitized.model_dump()
