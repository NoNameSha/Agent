"""Registry of representative (real) memory-framework backends.

Each entry is instantiated lazily (its module is only imported, and its
heavy third-party dependency only loaded, the first time that specific
backend is actually used) so that running the benchmark with one backend
never requires the others' dependencies to be installed.
"""
from typing import Dict

from .base import MemoryBackend

NAMES = ("mem0", "langmem", "langmem_procedural", "amem", "memtree", "memochat")


def _build(name: str) -> MemoryBackend:
    if name == "mem0":
        from .mem0 import Mem0Backend
        return Mem0Backend()
    if name == "langmem":
        from .langmem import LangMemBackend
        return LangMemBackend()
    if name == "langmem_procedural":
        from .langmem_procedural import LangMemProceduralBackend
        return LangMemProceduralBackend()
    if name == "amem":
        from .amem import AMemBackend
        return AMemBackend()
    if name == "memtree":
        from .memtree import MemTreeBackend
        return MemTreeBackend()
    if name == "memochat":
        from .memochat import MemoChatBackend
        return MemoChatBackend()
    raise ValueError(f"Unknown memory backend: {name}")


class _LazyRegistry:
    def __init__(self):
        self._instances: Dict[str, MemoryBackend] = {}

    def __getitem__(self, name: str) -> MemoryBackend:
        if name not in NAMES:
            raise KeyError(f"Unknown memory backend: {name}")
        if name not in self._instances:
            self._instances[name] = _build(name)
        return self._instances[name]

    def __contains__(self, name) -> bool:
        return name in NAMES


BACKENDS = _LazyRegistry()
