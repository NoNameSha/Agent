"""Official A-Mem backend (github.com/agiresearch/A-mem, `agentic_memory`).

Not on PyPI; install the real research code directly from its repo:

    pip install "git+https://github.com/agiresearch/A-mem.git"

Real mechanism: each record becomes a note; A-Mem's own
`AgenticMemorySystem` analyzes it with an LLM, embeds it (sentence
transformers), links it to similar existing notes, and can evolve
(rewrite) those linked notes' context/tags - true A-Mem link generation
and memory evolution, not a local approximation.

Isolation caveat: `AgenticMemorySystem.__init__` resets its whole ChromaDB
collection on construction (it was built for one long-lived agent, not
multi-tenant use). We only ever hold one session's system alive at a time
(run.py processes trials strictly sequentially and calls cleanup() before
the next trial's ingest()), which keeps that reset from crossing trials.
Do not call ingest() for a new session before cleanup() for the previous one.
"""
import os
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, split_model


class AMemBackend(MemoryBackend):
    name = "amem"

    def __init__(self):
        self._system = None
        self._session_id = None

    def _get(self, session_id: str, model: str):
        if self._session_id is not None and self._session_id != session_id:
            raise RuntimeError(
                "AMemBackend: previous session was not cleaned up before starting a new one "
                "(A-Mem resets its whole store per instance; sessions must run strictly sequentially)."
            )
        if self._system is None:
            try:
                from agentic_memory.memory_system import AgenticMemorySystem
            except ImportError as e:
                raise RuntimeError(
                    'Official A-Mem package not installed. Run: '
                    'pip install "git+https://github.com/agiresearch/A-mem.git"'
                ) from e
            _, llm_model = split_model(model)
            self._system = AgenticMemorySystem(
                llm_backend="openai", llm_model=llm_model, api_key=os.environ.get("OPENAI_API_KEY")
            )
            self._session_id = session_id
        return self._system

    def ingest(self, session_id: str, rows: List[Dict[str, Any]], model: str, embedding: str) -> None:
        system = self._get(session_id, model)
        for row in rows:
            system.add_note(row["raw"])

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        if self._system is None or self._session_id != session_id:
            return []
        return self._system.search(query, k=top_k)

    def cleanup(self, session_id: str) -> None:
        self._system = None
        self._session_id = None

    def stats(self, session_id: str) -> Dict[str, int]:
        if self._system is None or self._session_id != session_id:
            return {"generated_count": 0, "token_count": 0}
        notes = list(self._system.memories.values())
        texts = [getattr(n, "content", "") or "" for n in notes]
        return {"generated_count": len(notes), "token_count": count_tokens(*texts)}
