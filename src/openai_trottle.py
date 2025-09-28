# src/openai_throttle.py
import os, re, asyncio
from typing import Any
from openai import RateLimitError
from openai.resources.chat.completions import AsyncCompletions, Completions

_MAX_CONC = int(os.getenv("LLM_MAX_CONCURRENCY", "1"))
_RETRIES  = int(os.getenv("LLM_MAX_RETRIES", "4"))

_SEM = asyncio.Semaphore(_MAX_CONC)
_ORIG_ASYNC_CREATE = AsyncCompletions.create
_ORIG_SYNC_CREATE  = Completions.create

async def _rl_aware_sleep_from_msg(msg: str) -> None:
    m = re.search(r"try again in\s+([0-9]+(?:\.[0-9]+)?)s", msg, re.I)
    await asyncio.sleep(float(m.group(1)) if m else 1.0)

async def _async_create(self: AsyncCompletions, *args: Any, **kwargs: Any):
    async with _SEM:
        last_err = None
        for _ in range(_RETRIES):
            try:
                return await _ORIG_ASYNC_CREATE(self, *args, **kwargs)
            except RateLimitError as e:
                last_err = e
                await _rl_aware_sleep_from_msg(str(e))
            except Exception as e:
                last_err = e
                await asyncio.sleep(0.75)
        raise last_err

def _sync_create(self: Completions, *args: Any, **kwargs: Any):
    return _ORIG_SYNC_CREATE(self, *args, **kwargs)

AsyncCompletions.create = _async_create
Completions.create = _sync_create
