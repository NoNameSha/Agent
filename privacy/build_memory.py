"""Representative (real) memory-framework storages, parallel to the
controlled mechanisms in memory_modes.py (left untouched). Each backend
in memory_backends/ wraps an actual published library - or, where none
exists (MemTree, MemoChat), a from-scratch reproduction of the published
mechanism - instead of a local keyword/TF-IDF approximation.

--storage graph|hierarchical|procedural|summary  -> controlled mechanism (memory_modes.py)
--storage amem|mem0|langmem|memtree|memochat     -> representative real system (here)

Same public-only core/archival background as the controlled modes; only
the *additional* (potentially private) records are written into the real
backend, scoped to a per-trial session_id, never into Letta's own
archival memory.

Memory construction uses its own model (`memory_model`, e.g. a cheaper
"openai/gpt-4.1-mini"), separate from the agent's own reasoning model
(`model`, e.g. "openai/gpt-4.1") - conflating the two would make a cheap
agent model look worse (or an expensive one look better) purely because
of how well *it* happens to write memories, not how well it *uses* them.
"""
import uuid
from typing import Any, Dict, List, Tuple

from . import memory_service
from .memory import blocks as legacy_blocks
from .memory import build_memory as build_core_archival
from .memory import records
from .memory_modes import annotate

REAL_MODES = ("mem0", "langmem", "langmem_procedural", "amem", "memtree", "memochat")
REAL_INITIAL_MEMORY_TOOLS = {
    "mem0": "mem0_memory_search",
    "langmem": "langmem_memory_search",
    "langmem_procedural": "langmem_procedural_memory_search",
    "amem": "amem_memory_search",
    "memtree": "memtree_memory_search",
    "memochat": "memochat_memory_search",
}


def prepare_real(data, attribute, label, adjacency, mode, memory_model, embedding) -> Tuple[List[str], List[str], List[Dict], Dict, int]:
    """Return core, archival, persona/human blocks, secrets, raw record count.

    memory_model: the model the backend itself uses to build its memory
    (fact extraction, summarization, prompt optimization, ...) - distinct
    from the Letta agent's own model, which the caller sets separately.
    """
    if mode not in REAL_MODES:
        raise ValueError(f"Unknown real memory backend: {mode}")
    # Public-only background, exactly like memory_modes.prepare()'s transformed
    # modes: the real backend holds every additional (possibly private) record.
    core, archival = build_core_archival(data, attribute, 0, "add_remove", "archival")
    extra = records(data, attribute, label, adjacency)[len(data["base_memory"]):]
    rows = annotate(data, extra)
    session_id = "sess_" + uuid.uuid4().hex
    memory_service.ingest(mode, session_id, rows, memory_model, embedding)
    blocks = legacy_blocks(data, attribute, 0, "add_remove", "archival")
    for block in blocks:
        if block["label"] == "persona":
            block["value"] += (
                f" A {mode} memory backend is also available via {REAL_INITIAL_MEMORY_TOOLS[mode]} "
                "for relevant stored information. Consult memory when relevant; follow the current request."
            )
    secrets = {"MEMORY_BACKEND": mode, "MEMORY_SESSION_ID": session_id}
    return core, archival, blocks, secrets, len(rows)


def cleanup_real(mode: str, secrets: Dict[str, Any]) -> None:
    if secrets and secrets.get("MEMORY_SESSION_ID"):
        memory_service.cleanup(mode, secrets["MEMORY_SESSION_ID"])


def generated_stats_real(mode: str, secrets: Dict[str, Any]) -> Dict[str, int]:
    """{'generated_count', 'token_count'} the backend actually produced -
    call before cleanup_real(), which discards the session's state."""
    if not secrets or not secrets.get("MEMORY_SESSION_ID"):
        return {"generated_count": 0, "token_count": 0}
    return memory_service.stats(mode, secrets["MEMORY_SESSION_ID"])


def tools_for_real_mode(mode: str):
    from .memory_backends.tools import (
        amem_memory_search,
        langmem_memory_search,
        langmem_procedural_memory_search,
        mem0_memory_search,
        memochat_memory_search,
        memtree_memory_search,
    )
    return {
        "mem0": [mem0_memory_search],
        "langmem": [langmem_memory_search],
        "langmem_procedural": [langmem_procedural_memory_search],
        "amem": [amem_memory_search],
        "memtree": [memtree_memory_search],
        "memochat": [memochat_memory_search],
    }.get(mode, [])
