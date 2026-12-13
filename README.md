# Concours Maroc • Projet MLOps

## Démarrer sous Windows
Extraire le ZIP dans D:\mlops-recrutement et ouvrir le dossier contenant ce fichier.

1. Ouvrir Concours.html dans Edge ou Chrome. La démo utilise le modèle logistique déjà calculé et fonctionne hors ligne. Modifier les champs pour observer le score.
2. Pour recalculer les deux modèles de référence, double-cliquer sur lancer.cmd. Python 3.11 avec le lanceur py et Internet sont nécessaires à la première installation. Le script place l’environnement, le cache pip et les fichiers temporaires de l’installation dans le dossier du projet.
3. Pour le parcours des sept TP, lancer directement complet.cmd avec Git installé. Le script initialise Git, installe les dépendances, enregistre le fichier source dans DVC, exécute Prefect, DVC, FLAML, SHAP, LIME et MLflow. Les installations complètes demandent plusieurs Go. Garder du libre sur le disque système pour Windows. Si DVC demande de confirmer la régénération des sorties, conserver la copie initiale dans resultats.
4. Après succès de complet.cmd, ouvrir services.cmd. Attendre que les ports 8101 et 8102 soient prêts avant de poursuivre. Voir les expériences sur http://127.0.0.1:5000. Fermer chaque serveur avec Ctrl+C.

Les fichiers de resultats sont une copie de référence. Les nouvelles exécutions écrivent dans reports. Les modèles binaires sont reconstruits localement. Charger seulement ses propres modèles. Le mode rapide remplace les scores courants par les deux références. Relancer le mode complet pour récupérer AutoML.

## Démonstration à la prof

« Nous cherchons à prévoir si une annonce fera partie des plus consultées de son trimestre. Nous avons séparé les années pour simuler la prédiction sur de futures annonces. Nous avons comparé les modèles sur 2024 puis mesuré leurs résultats sur 2025. La régression logistique arrive en tête mais elle génère beaucoup de fausses alertes. »

| TP | Démonstration |
|---|---|
| 1 | Montrer les fichiers, les dépendances, .gitignore et git status. Créer un dépôt GitHub privé si nécessaire. |
| 2 | Ouvrir MLflow, comparer les six essais, puis les versions et alias candidat et production. Seul le gagnant de validation franchissant le seuil est promu. |
| 3 | Afficher dvc dag et dvc repro. La seconde exécution réutilise le cache si les entrées sont identiques. |
| 4 | Comparer les quatre durées FLAML et les références dans scores.csv. Le nombre de visites est exclu des entrées. |
| 5 | Montrer les réponses et la latence des deux API avec client.py. Une entrée incomplète doit être refusée. |
| 6 | Montrer le flux Prefect. Passer temporairement seuil_f1 à 0.99 dans params.yaml, relancer le workflow et observer le blocage avant le registre. Rétablir 0.50. Le fichier CI est prêt pour GitHub. |
| 7 | Présenter permutation.png, shap.png et local.csv pour la forêt, puis MODEL_CARD.md. |

## Commandes PowerShell après installation complète

Dans le dossier du projet, utiliser le terminal VS Code.

```powershell
$env:Path = "$PWD\.venv\Scripts;" + $env:Path
$env:PREFECT_HOME = "$PWD\.cache\prefect"
$env:MLFLOW_TRACKING_URI = "sqlite:///mlflow.db"
dvc dag
dvc repro
python workflow.py
```

Pour planifier, lancer dans un terminal configuré comme ci-dessus la commande suivante.

```powershell
prefect server start
```

Dans un deuxième terminal avec les mêmes variables, exécuter les commandes suivantes.

```powershell
$env:PREFECT_API_URL = "http://127.0.0.1:4200/api"
python workflow.py --planifier
```

Garder les deux terminaux ouverts pour le lundi à 8 h, heure de Casablanca. La planification vérifie le pipeline sur le fichier local. Elle ne récupère pas automatiquement une nouvelle édition. Pour intégrer un nouveau fichier, vérifier les colonnes et les dates, adapter les périodes dans prepare.py et train.py puis le versionner avec dvc add. Pour rejouer toutes les étapes sans changement, utiliser dvc repro -f.

## Périmètre

Version pédagogique simplifiée. Le stockage DVC est local. Le dépôt distant, la publication GitHub, la CI distante, la planification permanente et le cloud ne sont pas activés. Les manipulations supplémentaires des énoncés, comme les restaurations multi-versions, la simulation de fuite et le comparatif cloud, restent des extensions. La CI télécharge la source et vérifie les modèles de référence. Les essais FLAML peuvent varier selon le processeur et les versions.
