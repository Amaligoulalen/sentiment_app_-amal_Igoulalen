# TP5 · Suivi des expériences de sentiment

Le projet de ce dossier suit le kit MLOps publié sur Classroom. Il distingue positif, neutre et négatif. La démo à la racine utilise un autre jeu et deux classes avec abstention. Les deux fichiers joblib ne sont pas interchangeables.

## Installation depuis un clone

Dans PowerShell, depuis la racine du dépôt, avec Python 3.11 et Git.

```powershell
cd mlops
python -m venv .venv
$env:Path = "$PWD\.venv\Scripts;$env:Path"
python -m pip install -r requirements.txt
$env:MLFLOW_TRACKING_URI = "sqlite:///mlflow.db"
python src/make_demo.py
python -m dvc repro
python -m dvc repro
python -m dvc remote add --local -d sauvegarde "$HOME\sentiment-dvc"
python -m dvc push
python -m dvc exp run --set-param train.ngram_max=1
python -m dvc exp run --set-param train.ngram_max=3
python -m dvc exp show --no-pager
python -m dvc exp run --set-param train.ngram_max=2
python src/promote.py
python src/predict.py --registre "Le service est excellent"
python -m pytest -q
python -m mlflow ui --backend-store-uri sqlite:///mlflow.db --host 127.0.0.1 --port 5016
```

Le stockage DVC est local et son adresse reste dans `.dvc/config.local`. Sur un autre poste, régénérer les données avec le script avant de reproduire le pipeline. Les identifiants de runs changent à chaque nouvel entraînement. La version testée ici est MLflow 2.17.2, compatible avec le reste du projet, au lieu de la version 3 du kit. Les artefacts se trouvent dans l'onglet Artifacts. Voir le [rapport](RAPPORT.md).
