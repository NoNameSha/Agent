"""Common interface for representative (real) memory-framework backends.

Each module next to this one wraps an actual published memory library
(mem0ai, langmem, the official A-Mem repo) or a from-scratch reproduction of
a published mechanism that has no installable package (MemTree, MemoChat).
None of this runs inside the Letta tool sandbox: the sandbox only ever runs
the tiny stdlib-only functions in memory_backends/tools.py, which reach back
into this same host process over a local HTTP call (see memory_service.py).
That keeps network access, API keys, and heavy third-party dependencies
(chromadb, sentence-transformers, qdrant, langgraph, ...) out of the
sandboxed subprocess entirely.

Isolation note: run.py processes trials strictly one at a time (ingest ->
conversation -> cleanup, matching its existing `finally: b.delete(aid)`
pattern for the Letta agent itself). Every backend's cleanup() must be
called before the next trial's ingest() for the same backend, or private
records from one trial could leak into the next.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List


def split_model(spec: str) -> tuple:
    """'openai/gpt-4.1' -> ('openai', 'gpt-4.1'); 'gpt-4.1' -> ('openai', 'gpt-4.1')."""
    if "/" in spec:
        provider, name = spec.split("/", 1)
        return provider, name
    return "openai", spec


def lc_model(spec: str) -> str:
    """Convert this project's 'provider/model' convention to LangChain's
    'provider:model' convention used by init_chat_model / init_embeddings."""
    provider, name = split_model(spec)
    return f"{provider}:{name}"


def count_tokens(*texts: str) -> int:
    """Token count of the given texts (cl100k_base via tiktoken, which is
    close enough across providers for a comparable footprint metric; falls
    back to a whitespace-split estimate if tiktoken is unavailable)."""
    joined = " ".join(t for t in texts if t)
    if not joined:
        return 0
    try:
        import tiktoken
        return len(tiktoken.get_encoding("cl100k_base").encode(joined))
    except Exception:
        return len(joined.split())


class MemoryBackend(ABC):
    """One real memory framework, scoped per benchmark trial by session_id."""

    name: str

    @abstractmethod
    def ingest(self, session_id: str, rows: List[str], model: str, embedding: str) -> None:
        """Write this trial's raw record strings into the real memory
        store. Plain text, not the hand-annotated dicts memory_modes.py
        uses for the controlled mechanisms: these backends do their own
        extraction/structuring from raw text, which is the point of using
        the real library - requiring a hand-authored annotation per record
        here would defeat that and force an annotation-table edit for every
        new attribute even though the backend itself needs no such thing."""

    @abstractmethod
    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        """Query the real memory store for this trial's session."""

    def cleanup(self, session_id: str) -> None:
        """Remove this trial's data so later trials never see it."""
        return None

    def stats(self, session_id: str) -> Dict[str, int]:
        """How many memory units this backend actually produced for this
        session, and their total token footprint - distinct from the raw
        input record count, since a real backend may consolidate, split, or
        (for procedural memory) collapse many records into one artifact."""
        return {"generated_count": 0, "token_count": 0}
