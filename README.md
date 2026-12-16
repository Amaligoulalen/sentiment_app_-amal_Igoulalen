# Analyse de sentiment des avis clients

**Amal Igoulalen (@Amaligoulalen) et Siham Bouharfe (@Siham-Bouharfe)** · Développement et déploiement d’applications intelligentes

[![CI](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen/actions/workflows/ci.yml/badge.svg)](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen/actions)

L’API classe les avis en français. En dessous de 60 % de confiance, elle demande une relecture. Le modèle TF-IDF et régression logistique a obtenu un F1 macro de 0,879 sur les 58 avis de test. Le dossier [mlops](mlops/) contient un second exercice à trois classes.

## TP7 · Multi-RAG local

Dans le terminal VS Code du poste préparé, lancer `.\TP7.cmd`. L'[interface locale](http://127.0.0.1:8017/) interroge les documents du cours et affiche les passages retrouvés. Consulter le [guide de démonstration](docs/DEMO_TP7.md) et le [rapport avec les mesures](docs/RAPPORT_TP7.md).

## Démonstration Windows sur le poste préparé

Double-cliquer sur **DEMO.cmd** et garder la console ouverte. Le lancement ne nécessite ni téléchargement ni Docker. Utiliser **MLFLOW.cmd** pour consulter les expériences locales. Le [guide de présentation](docs/DEMO.md) contient les exemples et commandes de vérification.

| Démonstration | Adresse locale |
|---|---|
| Streamlit, avis individuel et CSV | http://127.0.0.1:8516 |
| FastAPI et Swagger | http://127.0.0.1:8016/docs |
| Client JavaScript | http://127.0.0.1:8116/?demo=1 |
| Suivi MLflow | http://127.0.0.1:5016 |

## Première installation sur un autre poste

Depuis un clone Git complet avec Python 3.11, exécuter dans PowerShell les commandes suivantes. L’installation initiale nécessite Internet. Les lanceurs Windows utilisent les environnements du projet.

```powershell
python -m venv .venv
$env:Path = "$PWD\.venv\Scripts;$env:Path"
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip install -e ".[ui]"
python -m pre_commit install
python src/make_demo.py
python src/train.py
if (!(Test-Path .env)) { Copy-Item .env.example .env }
python scripts/check_setup.py
python -m pytest -q --cov=api --cov-fail-under=95
python scripts/demo.py
```

Pour les exercices DVC et MLflow, [installer l’environnement distinct](mlops/README.md). Les modèles, les bases locales MLflow, les environnements, les caches et .env restent hors de Git. Les commandes ci-dessus régénèrent le modèle binaire. Ne pas remplacer ce fichier par le modèle à trois classes.

## Parcours des travaux

| Séance | Éléments vérifiables |
|---|---|
| TP1 · Cadrage | [Trois fiches](docs/cadrage/) et [journal](docs/journal-tp1-tp6.md) |
| TP2 · Apprentissage | [Mesures](models/metrics.json), [analyse des erreurs](docs/semaine2.md), [SHAP](src/expliquer.py) |
| TP3 · Interface | [Compte rendu TP1 à TP3](docs/compte-rendu.md), [seuil](docs/semaine3.md) |
| TP4 · Qualité | [Contrats, couverture, biais](docs/semaine4.md), [jeu d’or](data/jeu_or.csv) |
| TP5 · Interface HTTP | [Client et graphiques](ui/), [résultats](docs/semaine5.md) |
| TP6 · Distribution | [Fiche modèle](docs/fiche-modele.md), [notes](docs/semaine6.md), [paquet](pyproject.toml) |
| TP5 · MLOps | [Rapport et expériences](mlops/RAPPORT.md), [pipeline DVC](mlops/dvc.yaml) |
| TP6 · Docker | [Rapport et réception](docs/RAPPORT_TP6.md), [Compose](docker-compose.yml) |

Pour Docker avec un moteur local et un modèle entraîné, exécuter `python scripts/smoke_test.py --keep`, puis `docker compose down`. Les ports par défaut sont 8000 et 8501. Le profil optionnel `docker compose --profile tracking up -d --wait` utilise une base indépendante de celle du TP5. La réception automatisée est effectuée sur Linux. Un moteur distant via SSH exige un montage du modèle accessible depuis la VM et une redirection de ports.
