# Pipeline Automatisé de Télémétrie Système & Quotas Disque Linux

Chaîne complète d'acquisition, d'automatisation et d'analyse statistique de **quotas disque Linux** combinant scripts **Bash**, tâches **Cron**, traitement **Python** et visualisation **Matplotlib / Jupyter**.

## Architecture technique et concepts mis en œuvre

- **Provisioning & simulation système (`bash/`)** :
  - `init.sh` : installation du paquet `quota`, activation de `usrquota`/`grpquota` via `quotacheck`/`quotaon`, création des groupes (`etudiant`, `ens`) et définition des limites souples/strictes (`setquota` à `100K/110K` et `200K/210K`), puis enregistrement des tâches périodiques dans `crontab`.
  - `random.sh` : générateur de charge disque aléatoire modifiant les fichiers utilisateurs pour valider la télémétrie en conditions dynamiques.
- **Collecte automatisée (`bash/data.sh`)** :
  - Exécution minutée via Cron de `/usr/sbin/repquota /`, filtrage par `tail` et `awk`, horodatage Unix (`date +"%s"`) et journalisation CSV dans `data/quota_report.csv` (`timestamp,utilisateur,utilisation,limite`).
- **Pipeline d'analyse & visualisation (`python/`, `notebooks/`)** :
  - `recupdata.py` : ingestion CSV vers dictionnaire indexé par utilisateur (`csvToDict`), mise à plat (`dictToListe`), transposition matricielle (`transposer`) et sous-échantillonnage temporel (`obtenirDonneesParDuree`).
  - `statsGenerator.py` : calcul de métriques descriptives (minimum, moyenne, médiane, variance, écart-type, quartiles, pic d'augmentation entre deux échantillons, ratio d'occupation par rapport au quota).
  - `graph.py` & `notebooks/quota_analysis.ipynb` : génération de diagrammes circulaires, barres d'erreur asymétriques, courbes temporelles d'occupation et taux d'utilisation par compte.

> **Note :** les identifiants utilisateurs et UUID de partition d'origine ont été anonymisés (`tao`..`user_5`, `staff_1`..`staff_3`, `fstab.example`).

## Arborescence

```text
linux-quota-telemetry-pipeline/
├── bash/
│   ├── init.sh             # Provisioning utilisateurs, quotas et configuration Cron
│   ├── data.sh             # Collecteur périodique repquota -> CSV
│   ├── random.sh           # Générateur de variation aléatoire d'espace disque
│   └── fstab.example       # Exemple de configuration mount avec usrquota,grpquota
├── python/
│   ├── recupdata.py        # Chargement et structuration des séries temporelles CSV
│   ├── statsGenerator.py   # Calculs statistiques et ratios de quotas
│   └── graph.py            # Génération des visualisations Matplotlib
├── data/
│   ├── quota_report.csv    # Jeu de données collecté (anonymisé)
│   └── logdata.txt         # Journal d'exécution Cron (anonymisé)
├── notebooks/
│   └── quota_analysis.ipynb # Notebook synthétique d'analyse et restitution
├── requirements.txt
└── .gitignore
```

## Exécution

### 1. Lancer l'analyse statistique en Python (local / sans VM Linux)

```bash
pip install -r requirements.txt
cd python
python statsGenerator.py
python graph.py
```

Ou via le notebook interactif :

```bash
jupyter notebook notebooks/quota_analysis.ipynb
```

### 2. Déployer la collecte sur une VM Debian/Ubuntu de test (root)

Adapter les chemins d'installation (`/opt/quota-telemetry/`) et l'exemple `bash/fstab.example` avant d'exécuter :

```bash
sudo bash bash/init.sh
```
