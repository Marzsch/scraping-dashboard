#  Surf Dashboard – Pipeline de collecte et d’analyse (Partie 2)

Ce projet met en œuvre un **pipeline complet et reproductible** autour de données de surf, combinant :
- la **collecte automatisée des données** (scraping en Python),
- le **nettoyage, l’analyse et la visualisation** des données en R,
- la **reproductibilité de l’environnement R** via `renv`.

L’objectif est de démontrer une démarche structurée allant de la donnée brute jusqu’à un **tableau de bord interactif**.

---

## Objectifs du projet

Le projet vise à illustrer :
- la collecte automatique de données météorologiques liées au surf,
- leur transformation et structuration dans un environnement analytique,
- la construction d’indicateurs (KPIs) et d’un score métier,
- la restitution des résultats sous la forme d’un **tableau de bord clair et interactif**,
- la reproductibilité complète de l’environnement d’exécution.

---

## Structure du projet

```
part2/
├── dashboard_surf/            # Projet R : nettoyage, analyse et dashboard
│   ├── dashboard_surf.Rproj
│   ├── cleaning_script.R
│   ├── dashboard.Rmd
│   ├── renv/
│   └── renv.lock
│
└── surf_scrap/                # Scraping Python
    ├── scrap.py
    ├── __init__.py
    ├── Data extraction
    ├── scrap.py
    ├── scrap_terminal.py
    ├── Image
    ├── __pycache__
    └── Output/
        └── Surf.csv
        └── Carcans.csv        # Données brutes issues du scraping
```

---

## Données

### Source des données

Les données initiales sont générées par les scripts Python de scraping et enregistrées dans, on a en exemple l'output `Surf.csv` :

```
part2/surf_scrap/Output/Surf.csv
```

Ces données sont ensuite importées et nettoyées dans le projet R.

### Instruction d'exécution

1. Dézipper le dossier `part2`
2. Ouvrir le projet R `dashboard_surf.Rproj` :
3. Lancer le script de nettoyage : ``source("cleaning_script.R")``
4. Faire tourner le dashboard : ``rmarkdown::render("dashboard.Rmd")``



### Données analysées

Après nettoyage et transformation, le tableau de bord repose sur un fichier propre :

- **`Surf_clean.csv`**

Ce fichier contient les variables suivantes :

| Variable | Description |
|--------|-------------|
| `Date` | Jour de la prévision |
| `hour` | Créneau horaire |
| `wave_mean` | Hauteur moyenne des vagues (en mètres) |
| `wind_speed` | Vitesse du vent (en km/h) |
| `wind_direction` | Direction du vent |
| `is_north_wind` | Indique si le vent provient du Nord |

> ⚠️ Le nettoyage et la préparation des données sont réalisés en amont via `cleaning_script.R`.

---

## Méthodologie d’analyse

### Indice de qualité de la mer

Un **score composite de qualité de la mer**, compris entre **0 et 100**, est construit à partir des hypothèses suivantes :

- Une **bonne vague** correspond à une hauteur ≥ **1,0 m**
- Une **vitesse de vent acceptable** est ≤ **50 km/h**
- Une **direction favorable du vent** correspond à un vent venant du **Nord**
  (présence du mot *“Nord”* dans la direction)

Décomposition du score :

| Composante | Description | Points max |
|----------|-------------|------------|
| Score de vague | 50 points si la vague ≥ 1,0 m | 50 |
| Score de vent | Pénalisation progressive selon la vitesse du vent | 30 |
| Bonus direction | Bonus si le vent provient du Nord | 20 |
| **Total** | | **100** |

Ce score permet :
- d’identifier le **meilleur moment pour surfer**,
- d’alimenter une **jauge de qualité de la mer** dans le tableau de bord.

---

## Tableau de bord

Le tableau de bord est développé avec **flexdashboard** et thématisé via **bslib**.  
Il est structuré en **trois colonnes** :

### 1️⃣ Indicateurs clés (KPIs)
- Meilleur moment pour pratiquer le surf (jour et heure)
- Plus haute vague de la semaine
- Indice de qualité de la mer (jauge)

### 2️⃣ Graphiques temporels
- Évolution de la hauteur moyenne des vagues
- Évolution de la vitesse du vent

### 3️⃣ Tableau récapitulatif
- Jour
- Heure
- Hauteur moyenne des vagues
- Direction du vent

---

## Exécution du projet R

1. Dézipper le dossier `part2`
2. Ouvrir le projet R via :
   ```
   part2/dashboard_surf/dashboard_surf.Rproj
   ```
3. Restaurer l’environnement R :
   ```r
   renv::restore()
   ```
4. Lancer le nettoyage des données :
   ```r
   source("cleaning_script.R")
   ```
5. Générer le tableau de bord :
   ```r
   rmarkdown::render("dashboard.Rmd")
   ```

⚠️ Il est impératif d’ouvrir le projet via le fichier `.Rproj` afin de garantir le bon répertoire de travail.

---

## Technologies utilisées

### Langages
- **Python** (scraping)
- **R** (analyse et visualisation)

### Outils et packages R
- `flexdashboard`
- `bslib`
- `tidyverse`
- `plotly`
- `DT`
- `renv` (reproductibilité)

---

## Reproductibilité

- Aucun chemin absolu n’est utilisé.
- Toutes les dépendances R sont verrouillées dans `renv.lock`.
- Le projet est reproductible tel quel après décompression de l’archive.

---

## Remarque finale

Ce projet met en évidence une démarche complète et structurée de traitement de données, depuis leur collecte automatisée jusqu’à leur restitution sous forme de tableau de bord interactif.
