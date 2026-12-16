# Journal de vérification des TP1 à TP6

**Siham Bouharfe (@Siham-Bouharfe) et Amal Igoulalen (@Amaligoulalen)**<br>
[Dépôt initial du binôme](https://github.com/Siham-Bouharfe/sentiment_app_Bouharfe_a_Igoulalen_b) · [Copie personnelle](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen)

Ce relevé du 16 décembre 2026 rassemble les contrôles rejoués et les captures disponibles. Les anciens états intermédiaires et les captures absentes ne sont pas reconstitués. Les résultats actuels incluent les compléments du lot 1 et les contrôles Docker, ce qui explique les totaux supérieurs à ceux du début du semestre.

## TP1 · T0 à T6

Le diagnostic `python scripts/check_setup.py` a indiqué zéro erreur et zéro avertissement. Les trois [fiches](cadrage/) retiennent les règles métier pour les ordonnances, la recherche documentaire pour le règlement et le classement supervisé pour les avis. Le dépôt personnel reprend l'historique du binôme. Le test Git vérifie les deux auteurs et l'absence d'environnement virtuel commité.

Captures d'origine disponibles pour [l'environnement](captures/tp1-t4-check-setup-b.png), [les contributions](captures/tp1-t5-shortlog.png) et [les tests](captures/tp1-t6-pytest.png).

## TP2 · T7 à T13 et C6

Le pipeline de démonstration a donné un F1 macro de 0,879 et un rappel négatif de 0,931. La matrice compte 27 négatifs et 24 positifs bien classés. L'entraînement Allociné a été reproduit dans un clone indépendant. Voir le [compte rendu](compte-rendu.md). Sur le texte mixte de `python src/expliquer.py`, la somme des contributions SHAP avec la référence donne −0,1343, comme la sortie du modèle.

## TP3 · T14 à T20

L'API annonce son modèle sur /health. Les avis positifs et négatifs du fichier exemple reçoivent respectivement 0,777 et 0,7465 de confiance pour les deux premières lignes. Les tests couvrent le texte vide, les blancs, le dépassement de longueur, l'absence de modèle et les statuts d'erreur. Le [client JavaScript](../web/) a aussi été essayé sur un serveur local. Sa [capture antérieure](captures/client%20web.PNG) est conservée.

## TP4 · T21 à T27a

La suite locale de la racine a terminé avec 156 tests réussis, 97,62 % de couverture API et des avertissements de dépréciation, principalement dans SHAP. Les deux lignes manquantes sont celles du démarrage direct. Le contrôle du modèle refuse des classes incompatibles au lancement. Ruff et mypy sont passés au commit. Le [bilan du jeu d'or](semaine4.md) donne 13 prédictions correctes et 7 abstentions. Les 7 erreurs du jeu de test avant abstention apparaissent toutes sur les 17 avis avec retournement.

## TP5 · T28 à T34a

Le navigateur affiche « API prête ». Le fichier [avis_exemple.csv](../data/avis_exemple.csv) retourne six lignes. Deux graphiques montrent la répartition des verdicts et celle des confiances. Les cinq tranches de dix points à partir de 50 % contiennent respectivement 1, 1, 3, 1 et 0 avis. La session de test de panne a été isolée pour éviter que l'API reste indisponible dans le test suivant.

## TP6 · T35 à T41a

Le paquet 0.6.0 expose la commande sentiment. Les tests du chargement et de la version passent. La construction produit une roue et une archive source. Dans un environnement de contrôle hors dépôt, la roue installée avec les dépendances locales et le chemin du modèle explicite a répondu POSITIVE. Le tag v0.6.0 conserve la version historique. Voir la [fiche modèle](fiche-modele.md), [la commande](captures/tp6-t38-commande.png), [la roue](captures/tp6-t39-roue.png) et [l'installation externe](captures/tp6-t40-ailleurs.png).

## Prolongements publiés sur Classroom

Le [rapport MLOps](../mlops/RAPPORT.md) détaille les trois variantes et les seuils de promotion. Les 32 tests de ce dossier sont lancés séparément. Le [rapport Docker](RAPPORT_TP6.md) présente les neuf vérifications et les mesures du cache. Les deux jobs de la [CI du commit d6ce51f](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen/actions/runs/49774133705) ont réussi. Le [guide local](DEMO.md) regroupe les commandes utilisables pendant la présentation.
