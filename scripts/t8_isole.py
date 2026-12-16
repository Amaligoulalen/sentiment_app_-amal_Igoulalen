"""Rejouer les trois pièges dans deux index isolés sans altérer celui du cours."""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rag.generate import RagPipeline  # noqa: E402
from rag.index import Embedder, get_collection  # noqa: E402
from rag.ingest import ingerer  # noqa: E402
from rag.retrieve import Retriever  # noqa: E402

QUESTIONS = [
    "Comment installer Python ?",
    "Quelle est la taille maximale d'un chunk dans le cours ?",
    "Comment est configuré le modèle de langage ?",
]


def main():
    emb = Embedder()
    for mode in ("0", "1"):
        os.environ["RAG_NETTOYER"] = mode
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as dossier:
            col = get_collection(dossier)
            ingerer(col=col, emb=emb)
            ingerer(Path("pieges"), col=col, emb=emb)
            pipeline = RagPipeline(retriever=Retriever(emb, col))
            for question in QUESTIONS:
                result = pipeline.ask(question)
                sources = [hit["source"] for hit in result["hits"]]
                print(json.dumps(dict(nettoyage=mode, question=question, sources=sources,
                                      answer=result["answer"], llm=result["llm_appele"]),
                                 ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
