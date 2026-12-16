# Présentation en cinq minutes

## Avant de commencer

Dans le dossier du Bureau, double-cliquer sur **DEMO.cmd**. Laisser la fenêtre ouverte. Démarrer aussi **MLFLOW.cmd** et ouvrir http://127.0.0.1:5016. Si les services répondent déjà, les lanceurs rouvrent les pages. Le premier chargement peut prendre quelques secondes. Pour arrêter les services lancés au premier plan, utiliser Ctrl+C dans leurs consoles.

## 1 · Montrer la décision

Sur http://127.0.0.1:8516, saisir un avis puis choisir **Analyser**.

| Texte à copier | Observation |
|---|---|
| Livraison rapide, produit conforme, très satisfait | Positif, environ 78 % |
| Produit cassé et service injoignable, à fuir | Négatif, environ 75 % |
| xqzvb wlkptr grombu | Confiance proche de 52 %, relecture humaine |
| Trois espaces | Requête refusée |

L’abstention évite de présenter une prédiction incertaine comme une décision sûre. Le modèle a appris deux polarités. Un avis indéterminé attend une décision humaine.

## 2 · Traiter un fichier

Dans **Un fichier d’avis**, choisir `data/avis_exemple.csv`. Les six lignes donnent trois positifs, deux négatifs et une relecture. Montrer les graphiques, puis télécharger les résultats. Le fichier doit contenir une colonne nommée `text`.

## 3 · Montrer l’architecture

Ouvrir http://127.0.0.1:8116/?demo=1 pour le client JavaScript puis http://127.0.0.1:8016/docs. Dans Swagger, exécuter GET /health puis POST /predict avec `{"text":"Produit cassé et service injoignable, à fuir"}`. Essayer `{"text":"   "}` pour observer le statut 422. Les deux interfaces appellent la même API.

## 4 · Montrer les preuves

Ouvrir PowerShell à la racine. Les commandes suivantes ne modifient pas le modèle.

```powershell
$env:Path = "$PWD\.venv\Scripts;$env:Path"
$env:PYTHONUTF8 = "1"
python scripts/check_setup.py
sentiment --version
sentiment predict "Livraison rapide, produit conforme, très satisfait"
python src/evaluate.py
python src/courbe_seuil.py
python src/biais.py
python src/expliquer.py
python -m pytest -q --disable-warnings --cov=api --cov-fail-under=95
node --test web/client.test.mjs
python -m ruff check .
python -m mypy api
Get-ChildItem dist
```

Le seuil de 60 % envoie 16 des 58 avis à un agent. Deux erreurs subsistent parmi les 42 décisions automatiques. Les sept erreurs du modèle avant abstention concernent les avis avec retournement. SHAP explique comment les mots poussent la prédiction dans un sens ou dans l’autre. La commande de prédiction directe affiche le choix du modèle brut. L’API applique ensuite le seuil.

## 5 · Montrer MLflow, DVC et Docker

Dans MLflow, choisir l’expérience **sentiment-app**, comparer `ngram_range` et `f1_macro`, puis montrer le modèle enregistré **sentiment**, alias **champion**. Les mots seuls gagnent avec 0,8445. Le modèle de cet exercice apprend positif, négatif et neutre.

Dans une nouvelle console PowerShell à la racine, exécuter les commandes suivantes.

```powershell
cd mlops
$env:Path = "$PWD\.venv\Scripts;$env:Path"
$env:MLFLOW_TRACKING_URI = "sqlite:///mlflow.db"
$env:PYTHONUTF8 = "1"
python -m dvc repro
python -m dvc exp show --no-pager -n 15
python src/predict.py --registre "Le service est excellent"
$env:MLFLOW_TRACKING_URI = "sqlite:///tests-temp.db"
python -m pytest -q --disable-warnings
```

DVC doit indiquer que le pipeline est à jour. Le registre renvoie « positif ». Pour Docker, ouvrir le [rapport de réception](RAPPORT_TP6.md) et le [job Linux](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen/actions/runs/49700219159/job/153095432824). Les neuf contrôles y sont passés. Le contexte local-linux du poste utilise une VM distante via SSH. Les téléchargements y ont expiré. Préférer la démo native sur ce poste et conserver le rapport hors ligne.

## En cas de problème

- Si une fenêtre est déjà ouverte, vérifier les adresses avant de relancer le serveur.
- Si le modèle binaire manque, exécuter `python src/make_demo.py` puis `python src/train.py` depuis la racine avec le Python de .venv.
- Garder le dossier à son emplacement actuel. Après un déplacement, recréer les environnements selon le README. Ne pas lancer l’entraînement Allociné avant la présentation dans ce dossier, car il remplacerait le modèle de la démo.
- Si le réseau de la salle est coupé, les fichiers Markdown, les tests du modèle et les interfaces locales restent disponibles.
