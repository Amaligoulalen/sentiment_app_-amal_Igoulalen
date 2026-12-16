# TP6 · Déploiement de l’API de sentiment

Amal Igoulalen et Siham Bouharfe · Vérification du 16 décembre 2026

## Mesures de construction

[Exécution Linux du dépôt personnel](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen/actions/runs/49700219159/job/153095432824). Le script `scripts/measure_docker.py` travaille sur une copie temporaire du code. Elle contient un modèle factice de 1 Mio et un fichier .env sans secret. BuildKit réutilise des données entre les essais. Le volume transféré est donc incrémental. Les mesures de temps incluent la commande de build et excluent le contrôle du contenu de l’image.

| Version | Premier build mesuré | Après un commentaire Python | Après modification des dépendances | Taille Docker |
|---|---:|---:|---:|---:|
| v1 sans filtre | 25,45 s | — | — | 146,29 Mo |
| v1 filtrée | 24,78 s | 24,91 s | — | 146,29 Mo |
| v2 | 25,36 s | 0,42 s | 25,46 s | 146,30 Mo |
| v3 | 0,55 s avec cache | 0,41 s | — | 142,21 Mo |

Sans filtre, le contexte transféré faisait 1,06 Mo et le fichier .env était visible dans /app. Avec filtre, le transfert suivant faisait 625 octets et le fichier avait disparu. Les mesures v1 et v2 incluent une installation pip sans réutilisation de sa couche. La base Python était déjà présente. Les builds après modification du code en v2 et v3 affichent CACHED pour pip et respectent la cible de cinq secondes.

## Réception

Sortie de `python scripts/smoke_test.py` dans le job Docker cité ci-dessus.

```text
== Test de réception TP6 ==
Fichier .env absent : créé à partir de .env.example
1) Démarrage : docker compose up -d --wait --wait-timeout 180 --build
  [OK    ] docker compose up --wait (services healthy)
2) API
  [OK    ] GET /health répond 200 (code 200)
  [OK    ] l'API annonce son modèle ({"status":"OK","model":"tfidf-logreg (TP2, sentiment.joblib)"})
  [OK    ] POST /predict avis positif (pas NEGATIVE) ({"label":"POSITIVE","score":0.777,"text":"Livraison rapide, produit conforme, tr)
  [OK    ] POST /predict avis négatif (pas POSITIVE) ({"label":"NEGATIVE","score":0.7465,"text":"Produit cassé et service injoignable,)
  [OK    ] POST /predict texte vide refusé (422) (code 422)
3) Interface
  [OK    ] Streamlit répond (/_stcore/health) (code 200)
4) Hygiène de l'image
  [OK    ] l'API ne tourne pas en root (uid 10001)
  [OK    ] aucun .env dans l'image

5) Arrêt : docker compose down

Résultat : 9/9 vérifications réussies
```

## Réponses

1. **Cache.** En v1, COPY de toute l'application précède pip. Une modification du code change la couche parente et rend les suivantes inutilisables. En v2, seuls les besoins Python sont copiés avant pip. Modifier cette liste suffit à réinstaller les dépendances, comme le montrent les 25,46 secondes mesurées.
2. **Réseau.** L'écoute sur 0.0.0.0 accepte le trafic de l'interface réseau du conteneur. Une écoute sur sa boucle locale serait inaccessible depuis le réseau Compose. Le nom api est résolu par le DNS interne. Pour ui, localhost désigne le conteneur Streamlit. Les ports publiés restent limités à la boucle locale de l'hôte.
3. **Deux étapes.** La v3 économise 4,09 Mo, soit environ 2,8 %. Les bibliothèques scientifiques et Python restent nécessaires dans les deux images. Le gain augmente quand le constructeur a besoin de compilateurs et d'en-têtes absents de l'image finale.
4. **Modèle.** Le volume permet le remplacement sans reconstruction et la réutilisation d'une image pour plusieurs versions. Il faut fournir le bon fichier sur l'hôte et garantir sa compatibilité avec scikit-learn. Un déploiement hors ligne exigeant un retour arrière atomique pourrait embarquer le modèle dans une image immuable. L'API charge le fichier au démarrage, donc un remplacement exige son redémarrage.
5. **Secrets.** La v1 a copié le faux .env et transféré un objet inutile de 1 Mio. Un véritable secret resterait récupérable dans les couches. Un environnement virtuel local alourdirait aussi les transferts. Une clé réelle serait fournie à l'exécution par un gestionnaire de secrets ou un fichier monté en lecture seule, exclu de Git et du contexte.

## Difficultés et contributions

Le premier appel local a renvoyé `banner exchange: Connection to UNKNOWN port -1: Connection refused`. Le contexte local-linux cible une VM arrêtée. Son démarrage a rétabli Docker Engine. Les ports 8000 et 8501 hébergeaient déjà une autre application. La démo native utilise 8016 et 8516. Les mesures ci-dessus proviennent du runner Linux et ne préjugent pas des temps sur la VM Windows.

La base applicative provient des deux membres. Les modifications de conteneurisation du dépôt personnel ont été commitées sous le compte d'Amal avec l'aide de Codex et du kit pédagogique. Aucun commit Docker indépendant de Siham n'est attesté sur cette branche. Le profil tracking est défini, le test de réception couvre api et ui.
