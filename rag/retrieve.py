"""Recherche des passages les plus proches d'une question."""
from __future__ import annotations

from dataclasses import dataclass

from rag.compact import termes
from rag.index import Embedder, get_collection


@dataclass
class Hit:
    texte: str
    source: str
    section: str
    tp: str
    score: float          # score hybride normalisé


class Retriever:
    def __init__(self, emb: Embedder | None = None, col=None) -> None:
        self.emb = emb or Embedder()
        self.col = col if col is not None else get_collection()

    def search(self, question: str, k: int = 4, tp: str | None = None) -> list[Hit]:
        where = {"tp": tp} if tp else None
        res = self.col.query(query_embeddings=self.emb.encode([question]), n_results=min(max(k, 40), max(1, self.col.count())), where=where)
        q = question.lower().replace("tableau de bord", "interface").replace("suivi des expériences", "mlflow").replace("démarrer", "lancer")
        words = termes(q) - set("permet langage doit doivent quels quelle elle peuvent sans etre premier plutot fait faut quand avoir".split())
        hits = []
        for doc, meta, dist in zip(res["documents"][0], res["metadatas"][0], res["distances"][0], strict=True):
            coverage = len(words & termes(doc)) / max(1, len(words))
            score = .57 * (1 - dist) + .43 * coverage
            hits.append(Hit(doc, meta["source"], meta["section"], meta["tp"], score=score))
        return sorted(hits, key=lambda h: h.score, reverse=True)[:k]
