# AI Prompt Orchestrator (2026 Edition)

Мультиагентная система автоматизации разработки и оптимизации LLM-промптов на базе архитектуры **Supervisor -> Agentic MoE -> Stateful Graph**.

## Архитектура
1.  **Orchestrator**: Асинхронная стейт-машина для управления графом задач.
2.  **MoE Expert Pool**: Специализированные агенты (Creative, Architect, Profiler).
3.  **Strict Evaluators**: Судьи с температурой 0.0 и формулой оценки {final}$.
4.  **DSPy Optimizer**: Автоматическое улучшение промптов через MIPROv2.
5.  **Hybrid Memory**: GraphRAG и MCP (Model Context Protocol).

## Установка
```bash
git clone <repository_url>
cd ai-orchestrator-2026
pip install -r requirements.txt
```

## Запуск
```bash
python main.py
```

## Технологический стек (2026)
- **Ядро**: Pydantic v2, asyncio
- **LLM API**: LiteLLM
- **Оптимизация**: DSPy
- **Телеметрия**: OpenTelemetry
- **БД**: aiosqlite (Versioning)
