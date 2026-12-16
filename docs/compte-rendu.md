# Du tri des avis clients à la décision de s’abstenir

**Amal Igoulalen (@Amaligoulalen) et Siham Bouharfe (@Siham-Bouharfe)**<br>
TP1 à TP3 · Vérifications du 16 décembre 2026 · [Dépôt personnel](https://github.com/Amaligoulalen/sentiment_app_-amal_Igoulalen)

## 1. Le besoin et son cadrage

Un service client qui reçoit plusieurs centaines d’avis dans la journée doit décider lesquels lire en premier. Une phrase qui commence par un compliment peut se terminer par la description d’un produit cassé. Si le système classe cet avis parmi les clients satisfaits, une réclamation risque de rester sans réponse.

Le troisième cas de cadrage propose de prioriser les avis selon leur urgence. Le prototype traite une première partie du problème en repérant la polarité du texte. Une émotion négative peut justifier un examen rapide, mais le score affiché mesure la confiance du classifieur dans sa prédiction. Il ne mesure ni la gravité du problème ni le délai acceptable pour le résoudre. Un client peut décrire calmement un problème grave. Cette distinction limite les décisions que le service peut déléguer à l’application.

Le choix d’un apprentissage supervisé repose sur quatre critères. Pour **(a) les données**, l’historique des avis permettrait d’associer chaque message à la décision d’un agent. Les données de démonstration comportent seulement une étiquette positive ou négative. Pour apprendre l’urgence, il faudrait faire annoter des dossiers sur cette dimension et mesurer les désaccords entre agents. Pour **(b) la vérifiabilité**, un échantillon séparé permet de compter les réclamations manquées et les alertes injustifiées. Pour **(c) le coût**, un modèle linéaire sur le poste peut traiter chaque avis sans appel payant à un service extérieur. Pour **(d) les conséquences**, retarder une réclamation peut coûter plus cher que relire un compliment. Cela motive le suivi du rappel négatif et la possibilité d’une relecture.

## 2. L’architecture du dépôt

Le parcours d’un avis aide à comprendre l’organisation du code. Les fiches dans `docs/cadrage/` décrivent les utilisateurs et les risques. Le script `src/make_demo.py` produit les exemples. Dans `src/train.py`, le découpage précède l’apprentissage du vocabulaire et du classifieur. Le programme `src/evaluate.py` recharge ensuite le modèle et reconstitue la même partition pour expliquer ses erreurs.

Les transformations apprises et les coefficients sont conservés ensemble. Si l’interface reconstruisait son propre vocabulaire, la colonne qui représente « cassé » pendant l’entraînement pourrait représenter un autre mot au moment de la prédiction. Le pipeline évite ce décalage. Dans la version actuelle, le paquet `sentiment_app/` porte la prédiction. Le fichier historique `src/predict.py` reste accessible. L’API gère la validation et l’abstention. Streamlit appelle les routes HTTP et affiche les réponses. Les tests séparent le contrat de l’API, le calcul du modèle et le comportement de l’interface.

Le choix des fichiers suivis par Git répond à deux questions. De quoi un autre membre a-t-il besoin pour reproduire le calcul, et de quoi a-t-il besoin pour comparer deux versions ? Les sources, les dépendances, les tests et les petits exemples répondent à la première. Le fichier `models/metrics.json` répond à la seconde. Il rend lisibles les variations de score dans une revue de code. Le fichier binaire `models/sentiment.joblib` se régénère, dépend des versions des bibliothèques et se compare difficilement ligne par ligne. Il est exclu de Git, comme l’environnement virtuel et les paramètres privés. Le TP MLOps illustre séparément comment DVC et MLflow conservent des artefacts identifiables.

## 3. Le modèle et ses mesures

Le jeu de démonstration contient 145 avis positifs et 145 négatifs. La graine 42 fixe la partition et la stratification maintient les proportions entre les deux ensembles. Le modèle apprend sur 232 avis. Les 58 autres restent à l’écart de l’ajustement, y compris de celui du vectoriseur. Calculer les fréquences documentaires sur le corpus entier donnerait au modèle une information sur les textes utilisés pour l’évaluer. Même sans leurs étiquettes, cela changerait les termes retenus et leur poids.

Le vectoriseur TF-IDF conserve les mots et les couples de mots présents dans au moins deux documents d’entraînement. Une transformation logarithmique réduit l’influence des répétitions. La régression logistique pondère les termes pour obtenir un score de décision. Elle utilise des poids de classes équilibrés et une limite de mille itérations. Les deux expériences emploient la même méthode, chacune avec son propre vocabulaire appris.

| Corpus | Entraînement | Test | Termes | F1 macro | Exactitude | Rappel négatif |
|---|---:|---:|---:|---:|---:|---:|
| Démonstration | 232 | 58 | 316 | 0,8790 | 0,8793 | 0,9310 |
| Allociné | 16 000 | 4 000 | 149 529 | 0,9205 | 0,9205 | 0,9113 |

Le second entraînement a été exécuté dans un clone distinct pour garder le modèle de la démonstration disponible. Le script récupère les 20 000 critiques du fichier de validation Allociné, dont 10 204 négatives, puis applique le découpage 80/20 du TP. Les résultats de ce découpage ne constituent donc pas un score officiel sur le test du fournisseur. Le fichier de métriques à la racine décrit exclusivement la démonstration.

| Vérité sur le jeu de démonstration | Prédit négatif | Prédit positif |
|---|---:|---:|
| Négatif | 27 | 2 |
| Positif | 5 | 24 |

La première ligne montre que deux réclamations sur vingt-neuf seraient manquées lors d’un tri binaire. La seconde indique que cinq avis favorables mobiliseraient inutilement un agent. Le modèle donne ainsi trente-deux réponses négatives, dont vingt-sept correctes. Le rappel de 27/29 et la précision de 27/32 répondent à des questions différentes. Pour une responsable qui cherche à limiter les retards, le premier chiffre est essentiel. Pour planifier la charge de lecture, le second complète le diagnostic.

Le F1 macro dépasse le seuil fixé à 0,85 sur les deux corpus. Allociné donne un meilleur F1 et un rappel négatif légèrement inférieur. La taille des données, le domaine et la richesse du vocabulaire changent simultanément. Cette comparaison ne permet pas d’attribuer l’amélioration à une seule cause ni de conclure qu’un modèle entraîné sur le cinéma traiterait mieux les retours de commande.

## 4. L’analyse des erreurs

Un avis du test illustre le problème le plus coûteux pour le tri. « Service impeccable et livraison en avance sur le papier, sauf que ensuite produit cassé à l’arrivée. » L’étiquette attendue est négative. Le modèle répond positif. Le premier segment contient plusieurs expressions très favorables. Le dernier indique le motif de la réclamation. Un lecteur interprète la rupture et donne davantage d’importance à la conclusion.

Les bigrammes conservent un ordre local, par exemple « service impeccable ». La somme pondérée des caractéristiques ne représente toutefois pas la relation entre deux propositions éloignées. Une expression favorable contribue au score même quand la suite du message la remet en cause. Le mécanisme fonctionne aussi en sens inverse. Dans « Commande jamais reçue et remboursement en attente au début, sauf que ensuite je recommande sans hésiter », la prédiction reste négative malgré la conclusion positive.

L’analyse complémentaire de `src/biais.py` distingue les avis contenant un retournement. Les 41 avis directs sont bien classés. Parmi les 17 avis avec retournement, seulement dix sont corrects. Tous ces avis sont longs, ce qui pourrait faire soupçonner un effet de longueur. Pourtant, les dix avis longs et directs sont correctement classés. Pour isoler les deux effets, il faudrait notamment ajouter des textes courts avec retournement.

Sur un troisième avis qui passe d’un retour payant à un produit conforme, SHAP mesure une contribution cumulée de −1,0061 pour les termes présents défavorables et de +0,9177 pour les favorables. En ajoutant la référence et les contributions des termes absents, la somme donne −0,1343, identique à la sortie linéaire. La confiance négative de 53,35 % explique pourquoi l’application demande une relecture. Ces contributions décrivent le calcul du modèle et ne prouvent aucune intention particulière du client.

## 5. L’interface et le seuil d’incertitude

Le service expose une troisième réponse, INDETERMINE, quand la confiance maximale reste sous 60 %. Cette réponse correspond à une décision de transmettre l’avis à une personne. Elle se distingue d’une véritable classe neutre apprise sur des exemples annotés.

| Seuil | Décisions automatiques | Relectures | Erreurs automatiques | Exactitude parmi les décisions |
|---|---:|---:|---:|---:|
| 0,50 | 58 | 0 | 7 | 87,9 % |
| 0,60 | 42 | 16 | 2 | 95,2 % |
| 0,65 | 41 | 17 | 1 | 97,6 % |
| 0,70 | 37 | 21 | 0 | 100 % |

À 60 %, l’équipe reprend environ 28 % des avis et retire cinq erreurs de la file automatique. Le résultat final dépend encore de la qualité de la relecture. À 65 %, une seule lecture de plus aurait évité une erreur supplémentaire sur cet échantillon. Cette option mérite un essai sur d’autres données. Le résultat parfait observé à 70 % concerne seulement 37 décisions. Il serait imprudent d’en faire une garantie.

L’interface rend ce compromis visible. Le fichier de six avis donne trois réponses positives, deux négatives et une abstention. Le texte inconnu « xqzvb wlkptr grombu » obtient une confiance proche de 52 %. L’agent peut exporter les résultats et filtrer les lignes à examiner.

## 6. Les difficultés observées

La copie du Bureau ne contenait initialement ni historique Git ni modèle entraîné. Sans historique, les tests relatifs au binôme pouvaient être ignorés. Sans modèle, les contrôles de prédiction ne validaient pas le parcours réel. La reprise de l’historique du dépôt personnel a également restitué le client JavaScript. La génération des données puis l’entraînement ont permis de refaire les contrôles sur un modèle connu.

Les ports habituels de l’API et de Streamlit étaient occupés par une autre application. Le client utilisait une adresse fixe et pouvait donc appeler le mauvais serveur. Le lanceur de démonstration utilise des ports distincts et vérifie les services avant d’ouvrir l’interface. Un essai positif dans Streamlit et un essai négatif dans le navigateur ont donné respectivement 78 % et 74,7 % de confiance.

Enfin, un test de panne laissait le classifieur indisponible pour le test suivant dans la première exécution Linux. Le test de lot comptait alors trois erreurs. Une session indépendante par test et les mêmes versions de dépendances dans les environnements ont rétabli le résultat attendu. Cet incident montre l’intérêt de simuler les pannes sans partager leur état entre scénarios.

## 7. Avec le recul

Une prochaine itération commencerait par recueillir des messages réels anonymisés et demander à deux agents de distinguer polarité et urgence. Une validation indépendante servirait à choisir le seuil en fonction du coût d’une réclamation manquée et du nombre de lectures possibles. Le test final resterait réservé à la mesure. Avant de changer de modèle, une expérience simple consisterait à comparer les performances sur des paires où les mêmes propositions apparaissent en ordre inverse. Une amélioration sur ces paires serait plus informative qu’un gain moyen sur des avis déjà faciles.

## 8. Répartition du travail

L’historique attribue à Siham la structure initiale et les commits de l’interface Streamlit. Les commits d’Amal comprennent les identifiants du binôme, le client web et la fiche modèle. Les vérifications de décembre figurent sur le dépôt personnel d’Amal. Les contributions hors Git ne sont pas déduites des seules signatures.

## Outils d’aide à la rédaction

Codex a exécuté les contrôles, analysé les sorties et rédigé cette synthèse à partir du dépôt et des notes disponibles, sans attribuer aux membres une vérification manuelle non documentée.
