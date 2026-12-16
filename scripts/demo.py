"""Démonstration locale. Ctrl+C arrête uniquement les services lancés ici."""
import os
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
HOST = "127.0.0.1"
API = f"http://{HOST}:8016"
UI = f"http://{HOST}:8516"


def attendre(url, processus):
    for _ in range(120):
        if processus.poll() is not None:
            raise RuntimeError(f"Service arrêté avant le démarrage de {url}")
        try:
            with urlopen(url, timeout=2) as response:
                if response.status == 200:
                    return
        except (URLError, TimeoutError):
            pass
        time.sleep(0.5)
    raise TimeoutError(url)


def main():
    os.chdir(ROOT)
    os.environ["API_URL"] = API
    os.environ["MODEL_PATH"] = str(ROOT / "models/sentiment.joblib")
    for port in (8016, 8516, 8116):
        with socket.socket() as sock:
            if sock.connect_ex((HOST, port)) == 0:
                sys.exit(f"Port {port} occupé. Vérifiez si la démo est déjà ouverte : {UI}")
    if not Path(os.environ["MODEL_PATH"]).is_file():
        for script in ("src/make_demo.py", "src/train.py"):
            subprocess.run([sys.executable, script], check=True)
    services = []
    try:
        services.append(subprocess.Popen([
            sys.executable, "-m", "sentiment_app", "serve", "--port", "8016"
        ]))
        attendre(API + "/health", services[0])
        services.append(subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "ui/app.py",
            "--server.address", HOST, "--server.port", "8516",
            "--global.developmentMode=false", "--server.headless=true", "--browser.gatherUsageStats=false",
        ]))
        attendre(UI + "/_stcore/health", services[1])
        services.append(subprocess.Popen([
            sys.executable, "-m", "http.server", "8116", "--bind", HOST, "--directory", "web"
        ]))
        attendre("http://127.0.0.1:8116/", services[2])
        print("Client web http://127.0.0.1:8116/?demo=1")
        print(f"Interface {UI}   API {API}/docs   Arrêt Ctrl+C", flush=True)
        if "--no-browser" not in sys.argv:
            webbrowser.open(UI)
        while all(p.poll() is None for p in services):
            time.sleep(1)
        raise RuntimeError("Un service s'est arrêté.")
    except KeyboardInterrupt:
        pass
    finally:
        for process in reversed(services):
            if process.poll() is None:
                process.terminate()
            process.wait(timeout=10)


if __name__ == "__main__":
    main()
