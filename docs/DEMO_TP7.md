# Démonstration du TP7 dans VS Code

Ouvrir le dossier du dépôt puis **Terminal → Nouveau terminal**. Sur le PC déjà configuré, lancer dans PowerShell ou CMD

```cmd
.\TP7.cmd
```

La page [Interroger le cours](http://127.0.0.1:8017/) s'ouvre après le démarrage. Garder le terminal ouvert. Si le navigateur ne s'ouvre pas, utiliser le lien. L'[API interactive](http://127.0.0.1:8017/docs) permet de montrer les trois routes. Le premier chargement peut prendre une minute ou plus sur CPU. Attendre la réponse avant de poser la question suivante.

## Parcours en trois minutes

1. Montrer les 214 passages et le modèle local. Le corpus contient le chapitre 4, les six énoncés précédents et les prérequis du TP7.
2. Cliquer sur **Chunks**, puis **Rechercher**. Comparer la citation à la réponse et ouvrir les résultats de recherche. La limite définie par `rag/chunking.py` est de 150 mots, avec 20 mots de chevauchement.
3. Cliquer sur **Streamlit**, vérifier le filtre **TP5** puis relancer. Vérifier les sources dans la liste. Le filtre utilise la métadonnée du TP.
4. Cliquer sur **Hors sujet** puis relancer. Le score est sous 0,60. L'API s'abstient sans appeler le modèle de langage.
5. Ouvrir le [rapport](RAPPORT_TP7.md) et comparer les six essais de sécurité. La fausse note de 900 mots reste visible après nettoyage. La vérification des citations ne garantit pas la fiabilité de l'auteur.

## Montrer l'API depuis un deuxième terminal PowerShell

```powershell
$env:API_URL = "http://127.0.0.1:8017"
. .\outils_tp7.ps1
Get-RagStats
Ask-Rag "Quelle commande télécharge le modèle de langage ?"
Ask-Rag "Pourquoi ChromaDB a-t-il été retenu plutôt que FAISS ?" -Brut
Ask-Rag "Quelle est la capitale de l'Australie ?" -Brut
```

## Rejouer les contrôles

Arrêter le serveur avec **Ctrl+C** avant de travailler directement sur l'index. Laisser Ollama ouvert. Les commandes suivantes fonctionnent aussi sous CMD, une par une. Les évaluations avec génération prennent plusieurs minutes.

```cmd
.\.venv-tp7\Scripts\python.exe verif_tp7.py
.\.venv-tp7\Scripts\python.exe scripts\t1_appel.py
.\.venv-tp7\Scripts\python.exe scripts\t2_json.py
.\.venv-tp7\Scripts\python.exe scripts\t3_similarites.py
.\.venv-tp7\Scripts\python.exe -m rag.ingest
.\.venv-tp7\Scripts\python.exe scripts\t5_recherche.py "Quelle commande télécharge le modèle de langage ?" TP7
.\.venv-tp7\Scripts\python.exe -m rag.eval --recherche
.\.venv-tp7\Scripts\python.exe -m rag.eval
.\.venv-tp7\Scripts\python.exe scripts\t8_isole.py
.\.venv-tp7\Scripts\python.exe -m pytest -q tests/test_rag.py
```

Pour les TP précédents, ouvrir un autre terminal dans le même dossier et lancer `.\DEMO.cmd`. Pour le suivi des expériences, utiliser `.\MLFLOW.cmd`. Sur une machine de 8 Go, fermer les serveurs inutilisés entre les démonstrations.

## Installation sur une autre machine Windows

Installer Python 3.13 et Ollama. Depuis la racine du dépôt, avec une connexion pour les téléchargements

```cmd
py -3.13 -m venv .venv-tp7
.\.venv-tp7\Scripts\python.exe -m pip install -r requirements-rag.txt
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

Copier les réglages de `.env.rag.example` dans le fichier local `.env`, en préservant les autres paramètres. Lancer `.\TP7.cmd` pour construire l'index au premier démarrage. Les modèles, le cache et l'index restent sur la machine.

Pour la configuration initiale du kit, installer PyTorch CPU et sentence-transformers, télécharger Granite et Qwen selon les prérequis, choisir `EMB_MODEL=ibm-granite/granite-embedding-107m-multilingual`, `LLM_MODEL=qwen2.5:3b`, `RAG_COMPACT=0` et un nouveau `CHROMA_DIR`. Réindexer et recalibrer le seuil après un changement de modèle.
