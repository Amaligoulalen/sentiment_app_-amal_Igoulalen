"""Lance le TP7 sur la boucle locale, avec démarrage automatique d'Ollama."""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path
from urllib.request import urlopen

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")
load_dotenv(ROOT / ".env.rag.example")
HOME = "http://127.0.0.1:8017"
OLLAMA = "http://127.0.0.1:11434/api/tags"


def read(url):
    try:
        with urlopen(url, timeout=2) as r:
            return json.load(r)
    except (OSError, ValueError):
        return {}


def open_home():
    for _ in range(120):
        if read(HOME + "/health").get("rag"):
            if not os.environ.get("TP7_NO_BROWSER"):
                webbrowser.open(HOME)
            return
        time.sleep(1)


def main():
    if read(HOME + "/health").get("rag"):
        open_home()
        return
    if not read(OLLAMA):
        exe = shutil.which("ollama") or Path(os.getenv("LOCALAPPDATA", ".")) / "Programs/Ollama/ollama.exe"
        subprocess.Popen([str(exe), "serve"], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        for _ in range(45):
            if read(OLLAMA):
                break
            time.sleep(1)
        else:
            sys.exit("Ouvrez Ollama puis relancez TP7.cmd.")
    from rag.index import get_collection

    if not get_collection().count():
        from rag.ingest import ingerer
        print("Indexation des documents…")
        ingerer()
    import uvicorn
    print(f"TP7 ▶ {HOME}   •   Ctrl+C pour arrêter")
    threading.Thread(target=open_home, daemon=True).start()
    uvicorn.run("api.rag_main:app", host="127.0.0.1", port=8017)


if __name__ == "__main__":
    main()
