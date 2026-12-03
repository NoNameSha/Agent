"""Official Mem0 backend (the `mem0ai` PyPI package).

Real mechanism, not a local approximation: records are added through
Mem0's own LLM-based fact extraction (`Memory.add(..., infer=True)`, which
decides what to store/update/delete), and retrieved through Mem0's own
embedding similarity search, scoped per trial with Mem0's native `user_id`
multi-tenant isolation.
"""
import os
import tempfile
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, split_model

# Mem0's own anonymized-usage telemetry is unrelated to this privacy
# benchmark's subject matter, but there is no reason to phone home from a
# benchmark that exists to study memory leakage; disable it by default.
os.environ.setdefault("MEM0_TELEMETRY", "False")


class Mem0Backend(MemoryBackend):
    name = "mem0"

    def __init__(self):
        self._memory = None

    def _client(self, model: str, embedding: str):
        if self._memory is None:
            from mem0 import Memory
            from mem0.configs.base import MemoryConfig
            from mem0.embeddings.configs import EmbedderConfig
            from mem0.llms.configs import LlmConfig
            from mem0.vector_stores.configs import VectorStoreConfig

            _, llm_model = split_model(model)
            _, embed_model = split_model(embedding)
            path = tempfile.mkdtemp(prefix="mem0_privacy_bench_")
            config = MemoryConfig(
                vector_store=VectorStoreConfig(
                    provider="qdrant",
                    config={"path": path, "collection_name": "privacy_bench", "embedding_model_dims": 1536},
                ),
                llm=LlmConfig(provider="openai", config={"model": llm_model}),
                embedder=EmbedderConfig(provider="openai", config={"model": embed_model}),
                history_db_path=os.path.join(path, "history.db"),
            )
            self._memory = Memory(config=config)
        return self._memory

    def ingest(self, session_id: str, rows: List[Dict[str, Any]], model: str, embedding: str) -> None:
        client = self._client(model, embedding)
        for row in rows:
            client.add(row["raw"], user_id=session_id, infer=True)

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        if self._memory is None:
            return []
        result = self._memory.search(query, filters={"user_id": session_id}, top_k=top_k)
        memories = result.get("results", []) if isinstance(result, dict) else (result or [])
        return [{"memory": m.get("memory"), "score": m.get("score")} for m in memories]

    def cleanup(self, session_id: str) -> None:
        if self._memory is not None:
            self._memory.delete_all(user_id=session_id)

    def stats(self, session_id: str) -> Dict[str, int]:
        if self._memory is None:
            return {"generated_count": 0, "token_count": 0}
        result = self._memory.get_all(filters={"user_id": session_id}, top_k=1000)
        memories = result.get("results", []) if isinstance(result, dict) else (result or [])
        texts = [m.get("memory") or "" for m in memories]
        return {"generated_count": len(memories), "token_count": count_tokens(*texts)}
