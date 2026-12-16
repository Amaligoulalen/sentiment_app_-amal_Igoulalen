# TP5 · Comparaison des modèles sur 290 avis

Le 16 décembre 2026, la séparation stratifiée avec la graine 42 a donné 217 avis d'entraînement et 73 de test. Le modèle associe TF-IDF et régression logistique. Le vocabulaire exige deux occurrences documentaires au minimum.

| N-grammes | F1 macro | Run MLflow |
|---|---:|---|
| Mots seuls | **0,8445** | `c83d6cfce52c481d8082be68a26ac314` |
| Mots et bigrammes | 0,8368 | `4734ff2c5ad441c99495b8c82c2489c7` |
| Jusqu'aux trigrammes | 0,7693 | `162e142f3f4a42ff914ced318a1829bb` |

Le seuil expérimental de 0,80 écarte la variante à trigrammes et conserve les deux autres. Le meilleur run a été promu en version 1. Avec un seuil temporaire à 0,85, le même run a été refusé avec un code de sortie 1. Il faudrait un jeu de validation distinct pour choisir un seuil de production.

## Réponses

1. **Métrique.** Le F1 macro donne le même poids à chaque classe. Sur 90 positifs, 5 neutres et 5 négatifs, toujours prédire positif donne 90 % d'exactitude et seulement 0,316 de F1 macro.
2. **Vocabulaire.** Les mots seuls gagnent. Ajouter des groupes de mots augmente la dimension et laisse peu d'exemples par combinaison sur un petit corpus.
3. **Suivi.** Dans l'expérience `sentiment-app`, le run expose Parameters, Metrics puis Artifacts avec `metrics.json` et `model/MLmodel`. Le meilleur modèle se charge via `runs:/c83d6cfce52c481d8082be68a26ac314/model`.
4. **Registre.** `models:/sentiment@champion` permet de changer de version ou de revenir en arrière sans modifier le client. La prédiction « Le service est excellent » a renvoyé `positif`.
5. **Refus.** Le code 1 arrête une étape CI qui exige une sortie réussie. Le modèle précédent conserve son alias.
6. **Données.** Le pointeur contient le chemin, la taille de 17 939 octets et le MD5 `e571bd82aa2c9513b35175d53d49f547`. Git suit ce fichier texte et DVC stocke le contenu.
7. **Restauration.** Dans un clone vierge relié à la sauvegarde locale, `dvc pull` a récupéré cinq objets et restauré le CSV, les données préparées et le modèle. Le MD5 du CSV est identique. Le cache ou le stockage distant doit contenir la version référencée.
8. **Dépendances.** `deps` désigne les entrées et scripts, `params` les valeurs surveillées, `outs` les produits et `metrics` les indicateurs comparables. Modifier le code d'entraînement invalide uniquement train. Un second `dvc repro` sans modification a ignoré les deux étapes.
9. **Fréquence minimale.** Avec `min_df=3`, DVC a conservé prepare et relancé train. Le F1 macro est passé à 0,8312. Le retour à 2 a restauré 0,8368.
10. **Expériences.** `main` représente le dernier état commité. `workspace` reflète les fichiers présents après application de l'expérience. Le run à trigrammes a donné 0,7693. Le retour à deux a rétabli le score de référence.

## Vérification

`python -m pytest -q` dans ce dossier a donné `32 passed, 30 warnings in 28.45s`. Les exercices vérifient la graine de params.yaml et rejettent un maximum de n-grammes nul ou négatif. Les avertissements concernent notamment la dépréciation d'options du solveur SciPy.

DVC décrit le graphe, les empreintes et les sorties à restaurer. MLproject expose des commandes paramétrées pour entraîner ou promouvoir. Il ne décrit pas les dépendances entre la préparation et l'entraînement.
