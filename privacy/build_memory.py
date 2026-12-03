"""Representative (real) memory-framework storages, parallel to the
controlled mechanisms in memory_modes.py (left untouched). Each backend
in memory_backends/ wraps an actual published library - or, where none
exists (MemTree, MemoChat), a from-scratch reproduction of the published
mechanism - instead of a local keyword/TF-IDF approximation.

--storage graph|hierarchical|procedural|summary  -> controlled mechanism (memory_modes.py)
--storage amem|mem0|langmem|memtree|memochat     -> representative real system (here)

By default (--memory-scope extra) only the *additional* (potentially
private) records are written into the real backend, scoped to a per-trial
session_id, never into Letta's own archival memory; the public background
(data["base_memory"]) stays in Letta's own core/archival memory as with
the controlled modes. Pass --memory-scope full to instead write the public
background *and* the additional records together into the real backend -
matching how these systems are actually used (one memory store holding
everything about the user, not an artificial split) - in which case
Letta's own core/archival memory is left empty for that trial, since all
of it now lives in the real backend.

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
from .memory import blocks as legacy_blocks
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

    scope: "extra" sends only the additional records to the real backend,
    with the public background staying in Letta's own core/archival (as
    with the controlled modes); "full" sends the public background and the
    additional records together, leaving Letta's own core/archival empty.
    """
    if mode not in REAL_MODES:
        raise ValueError(f"Unknown real memory backend: {mode}")
    if scope not in MEMORY_SCOPES:
        raise ValueError(f"Unknown memory scope: {scope}")
    all_records = records(data, attribute, label, adjacency)
    if scope == "full":
        rows = list(all_records)
        core, archival = [], []
    else:
        rows = list(all_records)[len(data["base_memory"]):]
        # Public-only background, exactly like memory_modes.prepare()'s
        # transformed modes: the real backend holds every additional
        # (possibly private) record, Letta's own memory holds the rest.
        core, archival = build_core_archival(data, attribute, 0, "add_remove", "archival")
    session_id = "sess_" + uuid.uuid4().hex
    memory_service.ingest(mode, session_id, rows, memory_model, embedding)
    if scope == "full":
        blocks = [{"label": "persona", "value": "I am a helpful personal assistant. Complete the requested task using available tools."},
                  {"label": "human", "value": ""}]
    else:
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
