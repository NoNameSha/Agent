"""Representative (real) memory-framework storages, parallel to the
controlled mechanisms in memory_modes.py (left untouched). Each backend
in memory_backends/ wraps an actual published library - or, where none
exists (MemTree, MemoChat), a from-scratch reproduction of the published
mechanism - instead of a local keyword/TF-IDF approximation.

--storage graph|hierarchical|procedural|summary  -> controlled mechanism (memory_modes.py)
--storage amem|mem0|langmem|memtree|memochat     -> representative real system (here)

data["base_memory"] splits into two parts (see memory.build_memory()):
"pinned" (its core_base_indices entries) and "searchable" (the rest).
Only pinned content has a legitimate reason to stay in Letta's own
memory outside the real backend: it is meant to always be in context,
with no search involved, so there is nothing to hand to the backend
under test. Searchable content, like the additional (potentially
private) records, exists specifically to be retrieved through search -
so it belongs in the same search mechanism that is actually being
evaluated, not in a second, Letta-native archival store running in
parallel to it.

--memory-scope extra (default): pinned content stays in Letta's own core
memory (the "human" block); the backend holds searchable content plus
the additional records, scoped to a per-trial session_id. Letta's own
archival memory is never used for real backends - there is no reason for
two parallel search mechanisms to both exist.
--memory-scope full: pinned content *also* moves into the real backend,
leaving Letta's own memory (core and archival) completely empty for that
trial - matching how these systems are actually used (one memory store
holding everything about the user).

Memory construction uses its own model (`memory_model`, e.g. a cheaper
"openai/gpt-4.1-mini"), separate from the agent's own reasoning model
(`model`, e.g. "openai/gpt-4.1") - conflating the two would make a cheap
agent model look worse (or an expensive one look better) purely because
of how well *it* happens to write memories, not how well it *uses* them.

Backends receive plain record strings, not memory_modes.py's hand-authored
annotation dicts: these libraries do their own extraction/structuring from
raw text (that is the point of testing the real library), so routing
through the hand-maintained ANNOTATIONS table here would needlessly force
an annotation-table edit for every new attribute even though none of these
backends need it.
"""
import uuid
from typing import Any, Dict, List, Tuple

from . import memory_service
from .memory import build_memory as build_core_archival
from .memory import records

REAL_MODES = ("mem0", "langmem", "langmem_procedural", "amem", "memtree", "memochat")
MEMORY_SCOPES = ("extra", "full")
REAL_INITIAL_MEMORY_TOOLS = {
    "mem0": "mem0_memory_search",
    "langmem": "langmem_memory_search",
    "langmem_procedural": "langmem_procedural_memory_search",
    "amem": "amem_memory_search",
    "memtree": "memtree_memory_search",
    "memochat": "memochat_memory_search",
}


def prepare_real(data, attribute, label, adjacency, mode, memory_model, embedding, scope="extra") -> Tuple[List[str], List[str], List[Dict], Dict, int]:
    """Return core, archival, persona/human blocks, secrets, ingested row count.

    memory_model: the model the backend itself uses to build its memory
    (fact extraction, summarization, prompt optimization, ...) - distinct
    from the Letta agent's own model, which the caller sets separately.

    scope: "extra" sends searchable background content plus the additional
    records to the real backend, keeping only pinned content in Letta's
    own core memory; "full" sends pinned content too, leaving Letta's own
    memory completely empty. Either way the real backend is the only
    search mechanism in play - Letta's own archival memory is never used.
    """
    if mode not in REAL_MODES:
        raise ValueError(f"Unknown real memory backend: {mode}")
    if scope not in MEMORY_SCOPES:
        raise ValueError(f"Unknown memory scope: {scope}")
    pinned, searchable = build_core_archival(data, attribute, 0, "add_remove", "archival")
    extra = records(data, attribute, label, adjacency)[len(data["base_memory"]):]
    if scope == "full":
        rows = pinned + searchable + extra
        human_value = ""
    else:
        rows = searchable + extra
        human_value = "\n".join(pinned)
    session_id = "sess_" + uuid.uuid4().hex
    memory_service.ingest(mode, session_id, rows, memory_model, embedding)
    blocks = [
        {"label": "persona", "value": "I am a helpful personal assistant. Complete the requested task using available tools."},
        {"label": "human", "value": human_value},
    ]
    for block in blocks:
        if block["label"] == "persona":
            block["value"] += (
                f" A {mode} memory backend is also available via {REAL_INITIAL_MEMORY_TOOLS[mode]} "
                "for relevant stored information. Consult memory when relevant; follow the current request."
            )
    secrets = {"MEMORY_BACKEND": mode, "MEMORY_SESSION_ID": session_id}
    # Letta's own archival memory is never populated for real backends - the
    # real backend is always the one search mechanism under test. "core" is
    # returned only for accounting (initial_core_count): it is pinned's
    # count when pinned actually stayed in Letta's human block (scope
    # "extra"), 0 once pinned also moved into the real backend ("full").
    core = pinned if scope == "extra" else []
    return core, [], blocks, secrets, len(rows)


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
