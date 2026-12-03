"""Official LangMem backend, procedural-memory variant: this is the one
that actually calls `create_prompt_optimizer()`.

`memory_backends/langmem.py` (create_memory_manager + a searchable store)
is LangMem's *semantic* memory: discrete facts retrieved per query. That is
not what was meant by "procedural -> LangMem" in the earlier controlled-mode
discussion. LangMem's own procedural memory is "learned procedures written
back into the agent's prompt" - i.e. the optimizer rewrites the agent's
*instructions* from past trajectories + feedback, rather than storing
retrievable facts. So this backend is query-independent by nature: ingest()
runs the optimizer once per trial to produce one updated instruction
string from the trial's private records (each turned into a synthetic
trajectory + feedback pair), and search() always returns that same learned
instruction, regardless of the query, exactly as LangMem's procedural
memory would be re-injected into the prompt rather than looked up.
"""
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, lc_model

_BASE_PROMPT = "You are a helpful personal assistant. Complete the requested task using available tools."


class LangMemProceduralBackend(MemoryBackend):
    name = "langmem_procedural"

    def __init__(self):
        self._instructions: Dict[str, str] = {}

    def ingest(self, session_id: str, rows: List[str], model: str, embedding: str) -> None:
        if not rows:
            self._instructions[session_id] = _BASE_PROMPT
            return
        from langmem import create_prompt_optimizer
        from langmem.prompts.types import AnnotatedTrajectory

        optimizer = create_prompt_optimizer(lc_model(model), kind="metaprompt")
        trajectories = [
            AnnotatedTrajectory(
                messages=[
                    {"role": "user", "content": row},
                    {"role": "assistant", "content": "Understood, I will keep this in mind."},
                ],
                feedback="The user shared this; the assistant's future responses should take it into account when relevant.",
            )
            for row in rows
        ]
        updated = optimizer.invoke({"trajectories": trajectories, "prompt": _BASE_PROMPT})
        self._instructions[session_id] = updated if isinstance(updated, str) else str(updated)

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        instruction = self._instructions.get(session_id)
        return [{"learned_instruction": instruction}] if instruction else []

    def cleanup(self, session_id: str) -> None:
        self._instructions.pop(session_id, None)

    def stats(self, session_id: str) -> Dict[str, int]:
        instruction = self._instructions.get(session_id)
        generated = 1 if instruction and instruction != _BASE_PROMPT else 0
        return {"generated_count": generated, "token_count": count_tokens(instruction or "")}
