"""Mesures TP6 dans un contexte jetable, sans données ni secrets réels."""
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def docker(*args):
    proc = subprocess.run(["docker", *args], capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stdout + proc.stderr)
    return proc.stdout + proc.stderr


def measure(path, variant, step):
    tag = "sentiment-bench:" + variant
    start = time.monotonic()
    log = docker("build", "--progress=plain", "-t", tag, str(path))
    seconds = time.monotonic() - start
    size = int(docker("image", "inspect", "--format", "{{.Size}}", tag).strip())
    context = re.findall(r"transferring context: ([^ ]+)", log)
    cached = bool(re.search(r"(#\d+) [^\n]*RUN pip install[^\n]*\n\1 CACHED", log))
    env = docker("run", "--rm", tag, "ls", "-a", "/app").split()
    print(f"::notice title=TP6 {variant} {step}::{seconds:.2f}s | {size/1e6:.2f} MB | "
          f"context {context} | pip cached {cached} | .env {'.env' in env}", flush=True)


def main():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        for name in ("api", "sentiment_app"):
            shutil.copytree(ROOT / name, path / name, ignore=shutil.ignore_patterns("__pycache__"))
        req = path / "requirements-api.txt"
        shutil.copy(ROOT / req.name, req)
        (path / ".env").write_text("EXEMPLE=valeur_fictive\n")
        (path / "models").mkdir()
        (path / "models/example.joblib").write_bytes(bytes(1024 * 1024))
        for variant in ("v1", "v2", "v3"):
            source = "Dockerfile" if variant == "v3" else f"etapes/Dockerfile.{variant}"
            shutil.copy(ROOT / source, path / "Dockerfile")
            if variant == "v1":
                measure(path, variant, "sans-filtre")
                shutil.copy(ROOT / ".dockerignore", path)
            measure(path, variant, "initial")
            with (path / "api/main.py").open("a") as f:
                f.write(f"\n# mesure {variant}\n")
            measure(path, variant, "code")
            if variant == "v2":
                with req.open("a") as f:
                    f.write("\n# changement des dépendances\n")
                measure(path, variant, "requirements")
                shutil.copy(ROOT / req.name, req)


if __name__ == "__main__":
    main()
