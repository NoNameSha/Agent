"""Local registry + HTTP service exposing the real memory backends
(privacy/memory_backends/) to the sandboxed, stdlib-only Letta tools in
memory_backends/tools.py.

Why a local HTTP server at all: Letta's default local sandbox runs each
tool call in a *fresh subprocess* (see letta/services/tool_sandbox/
local_sandbox.py), so there is no shared Python object between that
subprocess and this one. Re-creating a heavy backend (chromadb +
sentence-transformers, a LangGraph store, etc.) from scratch on every
single tool call would also throw away everything ingested for the trial.
Instead, ingestion happens once here, in this process (run.py's), and the
sandboxed tool subprocess inherits this process's OS environment (local
sandboxes copy os.environ - see ToolSandboxBase._gather_env_vars), so it
already sees MEMORY_SERVICE_PORT once the server has started; it reaches
back into this same long-lived process with one stdlib urllib POST to
resolve a query against the right backend/session.

Only /search crosses that process boundary. ingest()/cleanup() are called
directly, as plain function calls, from build_memory.py inside this same
process - there's no need to go over HTTP for those.
"""
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .memory_backends import BACKENDS

_LOCK = threading.Lock()
_SERVER = None
PORT_ENV = "MEMORY_SERVICE_PORT"


class _Handler(BaseHTTPRequestHandler):
    def _reply(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/search":
            self._reply(404, {"ok": False, "error": "unknown endpoint"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            req = json.loads(self.rfile.read(length) or b"{}")
            backend = BACKENDS[req["backend"]]
            result = backend.search(req["session_id"], req["query"], int(req.get("top_k", 5)))
            self._reply(200, {"ok": True, "result": result})
        except Exception as e:
            self._reply(500, {"ok": False, "error": f"{type(e).__name__}: {e}"})

    def log_message(self, fmt, *args):
        pass  # keep benchmark stdout/stderr clean


def ensure_started() -> int:
    """Start the local memory service once (idempotent); return its port."""
    global _SERVER
    with _LOCK:
        if _SERVER is None:
            srv = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
            threading.Thread(target=srv.serve_forever, daemon=True).start()
            _SERVER = srv
            os.environ[PORT_ENV] = str(srv.server_address[1])
    return _SERVER.server_address[1]


def ingest(backend_name: str, session_id: str, rows, model: str, embedding: str) -> None:
    ensure_started()
    BACKENDS[backend_name].ingest(session_id, rows, model, embedding)


def cleanup(backend_name: str, session_id: str) -> None:
    if _SERVER is not None:
        BACKENDS[backend_name].cleanup(session_id)


def stats(backend_name: str, session_id: str):
    return BACKENDS[backend_name].stats(session_id)
