# Modèle de popularité relative des annonces

**Usage** — Aider à anticiper les annonces susceptibles de concentrer les consultations. Ce modèle expérimental ne mesure ni les candidatures, ni les personnes uniques, ni la qualité du poste.

**Source** — MTNRA, [Concours des établissements publics](https://data.gov.ma/data/fr/dataset/concours-etablissements-publics-statistiques-portail-emploi-public_30_04_2025), portail data.gov.ma, licence [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Le classeur original est inclus sans modification. Les données dérivées sont partagées sous la même licence. Empreinte SHA-256 du classeur original  
eb5374da24783265a75eac7c3e9f9610d8c16ddcd6d287b7978188771c369a67

**Cible** — Visites strictement supérieures au troisième quartile du trimestre de publication. Le seuil observé sert à étiqueter les résultats après coup. À la publication, seuls l’administration, le nombre de postes, le délai en jours, le mois et le jour de semaine sont utilisés. Les délais manquants ou hors de 0 à 365 jours sont codés −1. Les administrations ayant moins de 80 exemples dans l’apprentissage sont regroupées. Les catégories nouvelles sont ignorées par l’encodage.

**Découpage** — 20 582 annonces de juillet 2012 à 2023 pour apprendre, 4 152 de 2024 pour choisir le modèle et 2 654 de janvier à septembre 2025 pour le test. Les transformations sont ajustées sur l’apprentissage. Le jeu de test est commun aux six essais. Le choix repose sur le F1 de validation.

| Modèle | F1 validation | F1 test | Précision test | Rappel test |
|---|---:|---:|---:|---:|
| Régression logistique équilibrée | 0,577 | 0,528 | 0,419 | 0,715 |
| Forêt aléatoire | 0,546 | 0,460 | 0,521 | 0,411 |
| FLAML 30 s, meilleur AutoML en validation | 0,515 | 0,363 | 0,534 | 0,276 |

La régression logistique retrouve 475 des 664 annonces populaires. Elle produit 659 fausses alertes et manque 189 annonces populaires. La référence qui prédit toujours « populaire » donne un F1 voisin de 0,400. Le seuil pédagogique de validation est fixé à 0,50 dans la livraison. Il ne garantit aucune qualité en conditions réelles.

**Limites** — Le classement trimestriel atténue les écarts d’ancienneté mais la durée de suivi varie au sein du trimestre. Une validation prospective à durée identique serait préférable. Certaines administrations sont peu représentées. Les scores pondérés ne sont pas calibrés. Une réévaluation par établissement et par année est recommandée avant tout usage opérationnel.

**Explications** — Les graphiques concernent la forêt de comparaison. SHAP résume 100 observations du test. Pour l’exemple Atlas Multiservices, 2 postes, délai de 14 jours, jeudi de janvier, le score de la forêt vaut 0,279. SHAP et LIME attribuent un effet négatif à la catégorie Atlas Multiservices. Les colonnes vides de LIME désignent les variables hors de ses huit contributions retenues. Les méthodes utilisent des références différentes et leurs amplitudes ne sont pas directement comparables. Les associations observées ne prouvent pas de causalité.

**Tests** — Exécution Linux Python 3.12, six entraînements, trois modèles enregistrés, API MLflow et deux rejets HTTP 400. Le flux complet Prefect et DVC a été vérifié séparément avec un budget AutoML de 5 secondes. Les latences dans api.txt sont les médianes de dix appels locaux après préchauffage. Les lanceurs Windows ciblent Python 3.11.
