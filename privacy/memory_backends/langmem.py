"""Official LangMem backend (the `langmem` PyPI package from LangChain AI).

Real mechanism: records are consolidated into structured memories through
LangMem's own `create_memory_manager` (an LLM-driven extractor), stored in a
LangGraph `InMemoryStore` with semantic indexing, and recalled through that
store's own embedding similarity search - one store per trial, namespaced by
session_id, discarded on cleanup.
"""
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, lc_model


class LangMemBackend(MemoryBackend):
    name = "langmem"

    def __init__(self):
        self._stores: Dict[str, Any] = {}

    def _store(self, session_id: str, embedding: str):
        if session_id not in self._stores:
            from langgraph.store.memory import InMemoryStore

            self._stores[session_id] = InMemoryStore(index={"embed": lc_model(embedding), "dims": 1536})
        return self._stores[session_id]

    def ingest(self, session_id: str, rows: List[Dict[str, Any]], model: str, embedding: str) -> None:
        from langmem import create_memory_manager

        store = self._store(session_id, embedding)
        manager = create_memory_manager(lc_model(model), enable_inserts=True, enable_updates=False, enable_deletes=False)
        messages = [{"role": "user", "content": row["raw"]} for row in rows]
        extracted = manager.invoke({"messages": messages})
        for mem_id, content in extracted:
            value = content.content if hasattr(content, "content") else str(content)
            store.put((session_id,), str(mem_id), {"content": value})

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        store = self._stores.get(session_id)
        if store is None:
            return []
        results = store.search((session_id,), query=query, limit=top_k)
        return [{"content": r.value.get("content"), "score": r.score} for r in results]

    def cleanup(self, session_id: str) -> None:
        self._stores.pop(session_id, None)

    def stats(self, session_id: str) -> Dict[str, int]:
        store = self._stores.get(session_id)
        if store is None:
            return {"generated_count": 0, "token_count": 0}
        items = store.search((session_id,), limit=1000)
        texts = [i.value.get("content") or "" for i in items]
        return {"generated_count": len(items), "token_count": count_tokens(*texts)}
