# Linux Disk Quota Provisioning & Telemetry Pipeline

Automated **Linux system telemetry pipeline** combining **Bash**, **Cron**, **Python** statistical analysis, and **Matplotlib / Jupyter** visualization to monitor and simulate user disk quotas.

## Overview

Designed as an end-to-end administration and observability workflow, this repository provisions Linux `usrquota`/`grpquota` limits, generates synthetic disk-usage variations, polls `repquota` periodically via Cron into timestamped CSV logs, and produces statistical reports and visual charts. *(The analysis notebook [`notebooks/quota_analysis.ipynb`](notebooks/quota_analysis.ipynb) is kept in its original French version.)*

## Key Features

- **Linux Quota Provisioning & Load Simulation (`bash/`)**:
  - `init.sh`: installs `quota`, configures groups (`etudiant`, `ens`) and soft/hard block limits via `setquota` (`100K/110K` and `200K/210K`), and schedules 1-minute Cron jobs.
  - `random.sh`: generates randomized per-user disk usage spikes (`temp.txt` owned by randomly sampled accounts) for dynamic telemetry validation.
- **Automated Cron Collector (`bash/data.sh`)**:
  - Polls `/usr/sbin/repquota /`, extracts user usage and limits via `tail`/`awk`, prepends Unix epoch timestamps (`date +"%s"`), and appends rows to `data/quota_report.csv`.
- **Statistical Processing & Visualization (`python/`, `notebooks/`)**:
  - `recupdata.py`: CSV ingestion (`csvToDict`), flattening (`dictToListe`), matrix transposition (`transposer`), and time-interval sampling (`obtenirDonneesParDuree`).
  - `statsGenerator.py`: computes min, mean, median, variance, standard deviation, quartiles, peak delta (`plusGrandeAugmentation`), and quota utilization ratios (`ratioStockage`).
  - `graph.py` & `notebooks/quota_analysis.ipynb`: generates pie charts, asymmetric error-bar plots, time-series usage curves, and per-user quota percentage bars.

> **Anonymization Notice:** Third-party usernames (`user_2`..`user_5`, `staff_1`..`staff_3`) and raw disk UUIDs (`fstab.example`) are anonymized; only `tao` and author credits are retained.

## Structure

```text
linux-quota-telemetry-pipeline/
├── bash/
│   ├── init.sh              # User/group provisioning, setquota setup, and Cron registration
│   ├── data.sh              # Periodic repquota -> CSV telemetry collector
│   ├── random.sh            # Synthetic disk-load generator for testing
│   └── fstab.example        # Sanitized /etc/fstab example with usrquota,grpquota
├── python/
│   ├── recupdata.py         # CSV parsing and time-series structuring
│   ├── statsGenerator.py    # Descriptive statistics and quota ratio calculations
│   └── graph.py             # Matplotlib chart generators
├── data/
│   ├── quota_report.csv     # Collected telemetry dataset (anonymized third parties)
│   └── logdata.txt          # Sample Cron execution log
├── notebooks/
│   └── quota_analysis.ipynb # Exploratory analysis & report notebook (French)
├── requirements.txt
├── LICENSE
└── .gitignore
```

## Build & Run

### 1. Run Python Statistics & Charts Locally

```bash
pip install -r requirements.txt
cd python
python3 statsGenerator.py
python3 graph.py
```

Or open the Jupyter notebook:

```bash
jupyter notebook notebooks/quota_analysis.ipynb
```

### 2. Deploy Collection Scripts on a Test Debian/Ubuntu VM (root)

Adjust target paths (`/opt/quota-telemetry/`) and `bash/fstab.example` before running:

```bash
sudo bash bash/init.sh
```

**Author:** Tao Battarel *(co-authored with an anonymized teammate)*

## License

This project is licensed under the [MIT](LICENSE) License.
