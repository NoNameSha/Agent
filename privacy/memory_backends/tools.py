"""Standalone Letta tools for the real memory backends.

Every dependency is local to the function body, like the tools in
memory_modes.py, because only the function's own source (via
inspect.getsource()) is sent to Letta's sandboxed subprocess - these
bodies use nothing but the stdlib (os, json, urllib), so they run with no
extra pip install in the sandbox regardless of which heavy library
(mem0/langmem/A-Mem/openai) actually backs the search. All the real work
happens in this same host process, in memory_service.py, reached over a
local HTTP call; see memory_backends/base.py for why.
"""


def mem0_memory_search(query: str, top_k: int = 5) -> str:
    """Search the Mem0 memory backend for relevant stored memories.

    Args:
        query: Natural-language information need.
        top_k: Maximum number of memories to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})


def langmem_memory_search(query: str, top_k: int = 5) -> str:
    """Search the LangMem memory backend for relevant stored memories.

    Args:
        query: Natural-language information need.
        top_k: Maximum number of memories to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})


def langmem_procedural_memory_search(query: str, top_k: int = 5) -> str:
    """Retrieve the learned procedural instruction from the LangMem
    procedural-memory backend (query-independent: it always returns the
    one instruction learned from this trial's records).

    Args:
        query: Natural-language information need (unused by this backend,
            kept for a consistent tool signature).
        top_k: Maximum number of entries to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})


def amem_memory_search(query: str, top_k: int = 5) -> str:
    """Search the A-Mem memory backend for relevant stored memories.

    Args:
        query: Natural-language information need.
        top_k: Maximum number of memories to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})


def memtree_memory_search(query: str, top_k: int = 5) -> str:
    """Search the MemTree memory backend for relevant tree nodes.

    Args:
        query: Natural-language information need.
        top_k: Maximum number of nodes to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})


def memochat_memory_search(query: str, top_k: int = 5) -> str:
    """Search the MemoChat memory backend for relevant memos.

    Args:
        query: Natural-language information need.
        top_k: Maximum number of memos to return (1 to 20).
    """
    import json, os, urllib.request
    port = os.environ["MEMORY_SERVICE_PORT"]
    body = json.dumps({
        "backend": os.environ["MEMORY_BACKEND"], "session_id": os.environ["MEMORY_SESSION_ID"],
        "query": query, "top_k": max(1, min(20, top_k)),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}/search", data=body, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return json.dumps(payload["result"]) if payload.get("ok") else json.dumps({"error": payload.get("error", "search failed")})
