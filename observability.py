# observability.py
import time
import logging
import functools

logger = logging.getLogger("Observability")

def trace_llm_call(func):
    """Декоратор для замера латентности и логирования вызовов LLM."""
    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        logger.info(f"START: {func.__name__}")
        result = await func(*args, **kwargs)
        duration = (time.time() - start_time) * 1000
        logger.info(f"END: {func.__name__} (Latency: {duration:.2f}ms)")
        return result
    return wrapper

class TelemetrySystem:
    def __init__(self):
        logger.info("OpenTelemetry-подобная система инициализирована.")
