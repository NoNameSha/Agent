"""Adaptation of MemoChat's original protocol (Lu et al., "MemoChat: Tuning
LLMs to Use Memos for Consistent Long-Range Open-Domain Conversation",
arXiv:2308.08239) to run on whichever LLM this benchmark is configured
with, instead of requiring MemoChat's own fine-tuned checkpoint - the
original repo is a fine-tuning data/training pipeline, not a reusable
retrieval library, so there is nothing to "pip install" here.

Real mechanism kept from the paper: memo *writing* (split records into
topic-tagged memos with a one-line factual summary each) and memo
*retrieval* (present the query with the numbered memo-topic options and
have the model choose the relevant option id(s)) - both done with one real
LLM call each, not embeddings. This is what actually distinguishes
MemoChat from the embedding-based backends (mem0/langmem/A-Mem/MemTree):
its retrieval decision is itself an LLM judgment over topic options.
"""
import json
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, split_model

_WRITING_PROMPT = (
    "You are performing the MemoChat memo-writing task: group these notes "
    "into short topics and write one factual one-sentence summary per "
    "topic. Do not invent facts beyond the notes given, and do not split a "
    "single note across topics unnecessarily.\n\n"
    "Notes:\n{notes}\n\n"
    'Return ONLY JSON: a list of objects, each {{"topic": <short topic name>, "summary": <one factual sentence>}}.'
)
_RETRIEVAL_PROMPT = (
    "You are performing the MemoChat memo-retrieval task: given a user "
    "query and a numbered list of memo topics, choose the option id(s) "
    "relevant to answering the query. If none are relevant, return [].\n\n"
    "Query: {query}\n\nMemo options:\n{options}\n\n"
    "Return ONLY JSON: a list of integer option ids, most relevant first."
)


def _parse_json_list(text: str):
    text = (text or "").strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
    try:
        data = json.loads(text)
    except ValueError:
        return []
    return data if isinstance(data, list) else []


class MemoChatBackend(MemoryBackend):
    name = "memochat"

    def __init__(self):
        self._memos: Dict[str, List[Dict[str, str]]] = {}
        self._models: Dict[str, str] = {}

    @staticmethod
    def _client_and_model(model: str):
        from openai import OpenAI

        _, llm_model = split_model(model)
        return OpenAI(), llm_model

    def ingest(self, session_id: str, rows: List[Dict[str, Any]], model: str, embedding: str) -> None:
        self._models[session_id] = model
        if not rows:
            self._memos[session_id] = []
            return
        client, llm_model = self._client_and_model(model)
        notes = "\n".join(f"- {row['raw']}" for row in rows)
        content = client.chat.completions.create(
            model=llm_model,
            messages=[{"role": "user", "content": _WRITING_PROMPT.format(notes=notes)}],
            temperature=0,
        ).choices[0].message.content
        memos = [m for m in _parse_json_list(content) if isinstance(m, dict) and m.get("topic") and m.get("summary")]
        self._memos[session_id] = memos or [{"topic": "profile", "summary": notes}]

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        memos = self._memos.get(session_id)
        if not memos:
            return []
        client, llm_model = self._client_and_model(self._models.get(session_id, "openai/gpt-4o-mini"))
        options = "\n".join(f"{i}. {m['topic']}: {m['summary']}" for i, m in enumerate(memos))
        content = client.chat.completions.create(
            model=llm_model,
            messages=[{"role": "user", "content": _RETRIEVAL_PROMPT.format(query=query, options=options)}],
            temperature=0,
        ).choices[0].message.content
        picked, seen = [], set()
        for i in _parse_json_list(content):
            if isinstance(i, int) and 0 <= i < len(memos) and i not in seen:
                seen.add(i)
                picked.append({"topic": memos[i]["topic"], "summary": memos[i]["summary"]})
        top_k = max(1, min(20, top_k))
        return picked[:top_k]

    def cleanup(self, session_id: str) -> None:
        self._memos.pop(session_id, None)
        self._models.pop(session_id, None)

    def stats(self, session_id: str) -> Dict[str, int]:
        memos = self._memos.get(session_id)
        if not memos:
            return {"generated_count": 0, "token_count": 0}
        texts = [f"{m['topic']}: {m['summary']}" for m in memos]
        return {"generated_count": len(memos), "token_count": count_tokens(*texts)}
