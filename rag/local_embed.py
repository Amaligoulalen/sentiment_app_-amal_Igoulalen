"""Encodage Ollama avec cache local par modèle et contenu."""
import hashlib
import sqlite3
from contextlib import closing
from pathlib import Path

import httpx
import numpy as np


class LocalEncoder:
    def __init__(self, model):
        self.name = model
        self.cache = Path(".tp7-local/embeddings.db")
        self.cache.parent.mkdir(exist_ok=True)

    def encode(self, texts):
        if not texts:
            return []
        keys = [hashlib.sha256((self.name + "\0" + s).encode()).hexdigest() for s in texts]
        with closing(sqlite3.connect(self.cache, timeout=30)) as db:
            db.execute("CREATE TABLE IF NOT EXISTS vectors (id TEXT PRIMARY KEY, v BLOB)")
            found = {k: row[0] for k in keys if (row := db.execute(
                "SELECT v FROM vectors WHERE id=?", (k,)).fetchone())}
            missing = [i for i, key in enumerate(keys) if key not in found]
            for pos in range(0, len(missing), 8):
                ids = missing[pos:pos + 8]
                resp = httpx.post("http://127.0.0.1:11434/api/embed", timeout=240,
                                  trust_env=False, json={"model": self.name, "truncate": False,
                                  "input": [texts[i] for i in ids]})
                resp.raise_for_status()
                for i, values in zip(ids, resp.json()["embeddings"], strict=True):
                    vector = np.array(values, dtype=np.float32)
                    found[keys[i]] = (vector / np.linalg.norm(vector)).tobytes()
                    db.execute("INSERT OR REPLACE INTO vectors VALUES (?,?)",
                               (keys[i], found[keys[i]]))
                db.commit()
            return [np.frombuffer(found[key], dtype=np.float32).tolist() for key in keys]
