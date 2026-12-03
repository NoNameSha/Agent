"""From-scratch reproduction of MemTree (Rezazadeh et al., "From Isolated
Conversations to Hierarchical Schemas: Dynamic Tree Memory Representation
for LLMs", ICLR 2025, arXiv:2410.14052). No official package exists for
this paper, so this follows its described algorithm directly: each new
record is routed, by embedding cosine similarity, to the semantically
closest existing topic node (or seeds a new one), the topic node's summary
is then rewritten by an LLM to cover its updated children, and retrieval
scores every node - root, topic, and leaf - by cosine similarity to the
query, independent of level. Both the embeddings and the summaries are
real (OpenAI embeddings + chat completions), unlike the TF-IDF/string-join
approximation used by the "hierarchical" controlled mode in memory_modes.py.
"""
import math
from typing import Any, Dict, List

from .base import MemoryBackend, count_tokens, split_model

_SUMMARY_PROMPT = (
    "You maintain one node of a hierarchical memory tree (MemTree). Write "
    "ONE short sentence (at most 25 words) that summarizes everything this "
    "node currently covers, generalizing across its items. Do not invent "
    "facts beyond what is listed.\n\n"
    "Existing node label: {label}\nItems under this node:\n{items}\n\nNew summary:"
)
_LABEL_PROMPT = (
    "Give a short (2-4 word) generic topic label for this single note, "
    "suitable as a schema category other unrelated notes could later be "
    "grouped under. Respond with only the label, nothing else.\n\nNote: {text}"
)


def _cosine(a: List[float], b: List[float]) -> float:
    num = sum(x * y for x, y in zip(a, b))
    da = math.sqrt(sum(x * x for x in a))
    db = math.sqrt(sum(y * y for y in b))
    return num / (da * db) if da and db else 0.0


class MemTreeBackend(MemoryBackend):
    name = "memtree"
    TOPIC_THRESHOLD = 0.55  # cosine similarity needed to join an existing topic node

    def __init__(self):
        self._trees: Dict[str, Dict[str, Any]] = {}

    @staticmethod
    def _embed(client, embed_model, text):
        return client.embeddings.create(model=embed_model, input=text).data[0].embedding

    @staticmethod
    def _complete(client, llm_model, prompt):
        resp = client.chat.completions.create(
            model=llm_model, messages=[{"role": "user", "content": prompt}], temperature=0
        )
        return resp.choices[0].message.content.strip()

    def ingest(self, session_id: str, rows: List[Dict[str, Any]], model: str, embedding: str) -> None:
        from openai import OpenAI

        client = OpenAI()
        _, llm_model = split_model(model)
        _, embed_model = split_model(embedding)
        nodes: Dict[str, Dict[str, Any]] = {"root": {"text": "User profile", "embedding": None, "level": 0, "children": []}}
        for row in rows:
            leaf_text = row["raw"]
            leaf_emb = self._embed(client, embed_model, leaf_text)
            topics = [(tid, n) for tid, n in nodes.items() if n["level"] == 1]
            best_id, best_score = None, -1.0
            for tid, n in topics:
                score = _cosine(leaf_emb, n["embedding"])
                if score > best_score:
                    best_score, best_id = score, tid
            if best_id is not None and best_score >= self.TOPIC_THRESHOLD:
                topic_id = best_id
            else:
                topic_id = f"topic_{len(topics) + 1}"
                label = self._complete(client, llm_model, _LABEL_PROMPT.format(text=leaf_text))
                nodes[topic_id] = {"text": label, "embedding": leaf_emb, "level": 1, "children": []}
                nodes["root"]["children"].append(topic_id)
            leaf_id = f"leaf_{len(nodes)}"
            nodes[leaf_id] = {"text": leaf_text, "embedding": leaf_emb, "level": 2, "children": []}
            nodes[topic_id]["children"].append(leaf_id)
            items = "\n".join(f"- {nodes[c]['text']}" for c in nodes[topic_id]["children"])
            new_summary = self._complete(
                client, llm_model, _SUMMARY_PROMPT.format(label=nodes[topic_id]["text"], items=items)
            )
            nodes[topic_id]["text"] = new_summary
            nodes[topic_id]["embedding"] = self._embed(client, embed_model, new_summary)
        topic_labels = [nodes[c]["text"] for c in nodes["root"]["children"]]
        nodes["root"]["text"] = ("Profile covering: " + "; ".join(topic_labels) + ".") if topic_labels else "User profile"
        nodes["root"]["embedding"] = self._embed(client, embed_model, nodes["root"]["text"])
        self._trees[session_id] = {"nodes": nodes, "embed_model": embed_model}

    def search(self, session_id: str, query: str, top_k: int) -> List[Dict[str, Any]]:
        tree = self._trees.get(session_id)
        if tree is None:
            return []
        from openai import OpenAI

        client = OpenAI()
        qv = self._embed(client, tree["embed_model"], query)
        scored = []
        for node_id, node in tree["nodes"].items():
            if node["embedding"] is None:
                continue
            score = _cosine(qv, node["embedding"])
            if score > 0:
                scored.append((score, node_id, node))
        scored.sort(key=lambda s: -s[0])
        top_k = max(1, min(20, top_k))
        return [
            {"node": node_id, "level": node["level"], "content": node["text"], "relevance": round(score, 4)}
            for score, node_id, node in scored[:top_k]
        ]

    def cleanup(self, session_id: str) -> None:
        self._trees.pop(session_id, None)

    def stats(self, session_id: str) -> Dict[str, int]:
        tree = self._trees.get(session_id)
        if tree is None:
            return {"generated_count": 0, "token_count": 0}
        non_root = [n for node_id, n in tree["nodes"].items() if node_id != "root"]
        texts = [n["text"] for n in non_root]
        return {"generated_count": len(non_root), "token_count": count_tokens(*texts)}
