# Semaine 6 : le paquet, notes du binôme

## 1. Pourquoi le modèle n'est-il pas dans la roue ? Comment le paquet le trouve-t-il ?

Le modèle n'est pas dans la roue car il est volumineux, généré par l'entraînement et exclu de Git. Un modèle a son propre cycle de vie. Le paquet cherche le fichier standard dans `models/` ou utilise le chemin fourni par la variable d'environnement `SENTIMENT_MODELE`.

## 2. Qu'est-ce qui a changé dans api/model.py quand predict() est entré dans le paquet, et pourquoi est-ce mieux ?

Avant, `api/model.py` modifiait `sys.path` pour importer `predict` depuis `src/`. Maintenant, `predict.py` vit dans `sentiment_app/`, et `api/model.py` l'importe proprement avec `from sentiment_app.predict import ...`. C'est mieux car l'API n'a plus à bricoler le chemin de Python, ce qui évite les conflits et rend le code plus propre.

## 3. Pourquoi scikit-learn est-il épinglé dans pyproject.toml ?

Un modèle sauvegardé (`.joblib`) ne peut être relu qu'avec la version exacte de scikit-learn qui l'a produit. Si on installe une version plus récente, on risque une erreur `AttributeError`. C'est pourquoi `pyproject.toml` déclare `scikit-learn>=1.5,<1.6` (épinglage).
