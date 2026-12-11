# **PhalanxSENTINEL:** Cybersecurity for Robotic Warehouse Automation
### **Team Phalanx:** Robert Thompson (Team Lead), Emmanuel Ababio, Nichelle Graf
#### ITAI 2376 Deep Learning | Applied AI and Robotics  |  Houston City College  |  Fall 2026

Multi-agent AI system for detecting cyber threats against robots, PLCs, and industrial sensors in an automated warehouse environment. Three detection agents feed an orchestrator that tags findings with real MITRE ATT&CK for ICS technique IDs and defensive controls from NIST CSF 2.0, IEC 62443, NIST SP 800-82 Rev. 3, and MITRE D3FEND.

---

## For graders and reviewers

The [main project README](../README.md) links to the final ITAI 2376 report, demonstration video and reflections. The phase documents below are supporting materials from the earlier development history.

| Phase | Weeks | Primary Deliverable | Supporting Documents |
|---|---|---|---|
| Phase 01 | 1-3 | [Initial Advance (slide deck)](docs/phase01-initial-advance.pptx) | [Phase 01 markdown](docs/phase01-initial-advance.md) |
| Phase 02 | 4-6 | [Phase 02 Data Report](docs/phase02-data-report.md) | - |
| Phase 03 | 7-10 | **[Phase 03 Deliverable (Word)](docs/Phalanx_Phase03_Deliverable.docx)** or [PDF](docs/Phalanx_Phase03_Deliverable.pdf) | [Model Report](docs/phase03-model-report.md), [Limitation Fixes](docs/phase03-limitation-fixes.md) |
| Phase 04 | 11-12 | Integration, red team dry run, final delivery | - |

### Run the deep-learning build 

```bash
git clone https://github.com/Nichelleg/PhalanxSENTINEL_DeepLearning-Final-Project.git
cd PhalanxSENTINEL_DeepLearning-Final-Project/phalanx_core
make setup   # install dependencies (includes TensorFlow)
make dl      # data + train both neural nets + KEV ranker + orchestrator
make test    # pytest suite
```

The seed in `config.yaml` is `null`, so every run draws fresh randomness. Data, splits, and network weights change each cycle, and the reported numbers move with them. Nothing is cached or pinned to a lucky run. Rerun `make dl` twice and the metrics differ, which is the honest signal that the pipeline actually trains instead of printing stored numbers.

Google Colab (recommended for graders): open [`notebooks/PhalanxSENTINEL_DeepLearning_ITAI2376.ipynb`](notebooks/PhalanxSENTINEL_DeepLearning_ITAI2376.ipynb) in a fresh Colab runtime and run the setup and pipeline cells in order. The live CISA KEV catalog returns 1,700+ real entries on Colab.

## Honest scope statement

This repository is an **academic research baseline**, not a production security product. It uses **synthetic warehouse OT telemetry** generated in pure Python because the Factory I/O + OpenPLC + ROS 2 stack from the proposal is not yet set up. The synthetic data is shaped to mirror real OT telemetry so the preprocessing, feature engineering, and model code transfers directly when a real simulation feeds the pipeline.

All metrics below come from actually running the code in this repo. No hand-waved numbers.

## What the system does

| Agent | Job | Operational model (now) | Phase 02 baseline (kept for reference) |
|---|---|---|---|
| Agent 1 | Detect anomalies in OT network traffic | Keras neural net on 15 network-window features | Isolation Forest |
| Agent 2 | Rank unpatched ICS vulnerabilities to fix | Logistic ranker with CISA KEV external label | Rule-based CVSS + exposure + age |
| Agent 3 | Detect spoofed commands and robot deviations | Keras neural net on 7 robot features | Mahalanobis distance threshold |
| Orchestrator | Correlate agent outputs; tag with ATT&CK for ICS | Loads both neural nets + the KEV ranker, fires on score, counts false positives | Rule-based mapping to T0836, T0855, T0832, T0814, T0859, T0866, T0863 |

The operational path is deep learning (`make dl`). The tree and statistical models (XGBoost, Random Forest, Isolation Forest, Mahalanobis) stay in the repo under `make phase03` for the Capstone comparison in two weeks.

## Deep-learning results (one representative cycle; your run will differ)

The seed is unpinned, so these numbers move every run. The point is not a headline score, it is an honest detector. The figures below are one cycle, not a fixed claim.

| Agent | Model | F1 | Precision | Recall | PR-AUC |
|---|---|---|---|---|---|
| Agent 1 | Keras MLP on network features | ~0.40 | ~0.70 | ~0.30 | ~0.67 |
| Agent 3 | Keras MLP on robot-integrity features | ~0.75 | ~0.79 | ~0.73 | ~0.85 |
| Agent 2 | Logistic ranker, CISA KEV external label | Precision@10 reported on real KEV labels; CV ROC-AUC well below 1.0 (not tautological) |

Agent 1 recall is capped on purpose. Attacks that only touch the PLC (T0836 Modify Parameter, T0832 Manipulation of View) leave network traffic normal, so a network detector cannot see them. That is a real limitation, reported rather than hidden. The orchestrator fires on the model score alone and counts false positives, so [`reports/phase03/consolidated_alerts.json`](reports/phase03/consolidated_alerts.json) shows true precision instead of a pre-filtered success story.

Metrics JSON: [`reports/phase03/agent1_dl_metrics.json`](reports/phase03/agent1_dl_metrics.json), [`reports/phase03/agent3_dl_metrics.json`](reports/phase03/agent3_dl_metrics.json), [`reports/phase03/agent2_kev_metrics.json`](reports/phase03/agent2_kev_metrics.json)

## Make targets

```bash
make setup       # install dependencies (includes TensorFlow)
make dl          # OPERATIONAL deep-learning path: data + both neural nets + KEV ranker + orchestrator
make demo        # live single-window demo using the trained neural nets
make test        # pytest suite
make phase03     # tree/statistical models, kept for the Capstone comparison
make baseline    # Phase 02 unsupervised baselines
make multi-seed  # variance report across seeds (tree models)
```

`make dl` runs in a couple of minutes on a laptop. Because the seed is unpinned, two runs give different numbers on purpose.

## Dataset generated by the pipeline

| Stream | Rows | Rate | File |
|---|---|---|---|
| PLC telemetry (conveyor speed registers) | 192,000 | 10 Hz | `data/raw/plc_telemetry.parquet` |
| Robot joint states (commanded vs actual, torque) | 1,728,000 | 20 Hz | `data/raw/robot_states.parquet` |
| Network flow summaries (1-second windows) | 4,800 | 1 Hz | `data/raw/network_flows.parquet` |
| **Total labeled rows** | **1,924,800** | | |

- 8 scenarios (4 normal, 4 attack) at 10 minutes per scenario.
- Attack scenarios inject one of 7 MITRE ATT&CK for ICS techniques each.
- Train / val / test split: 70 / 15 / 15, stratified by `attack_class`, unpinned seed (fresh split each run).

## Real threat data integrated

- **MITRE ATT&CK for ICS v18** - downloaded live from `github.com/mitre-attack/attack-stix-data`. All 7 target techniques resolve. (`data/threat/attack/techniques_lookup.json`)
- **CISA ICS Advisories** - live fetch from `cisa.gov` with a bundled 25-advisory fallback. 2024-2025 advisories across Siemens, Rockwell, Schneider, ABB, Mitsubishi, FANUC, Omron, and others. (`data/threat/cisa/advisories_flat.csv`)

## Project layout

```
PhalanxSENTINEL/
  README.md                                 # this file
  Makefile                                  # setup | data | baseline | eda | test
  config.yaml                               # all seeds and paths
  requirements.txt                          # pinned minimums
  .github/workflows/ci.yml                  # GitHub Actions pipeline test
  collectors/
    generate_synthetic.py                   # pure-Python synthetic OT data generator
    fetch_attack.py                         # downloads MITRE ATT&CK ICS STIX bundle
    fetch_cisa.py                           # fetches CISA ICS advisories (with fallback)
  pipeline/
    clean.py                                # cleaning + removal reasons report
    features.py                             # per-agent feature engineering
    split.py                                # stratified 70/15/15 split
  agents/
    agent1_anomaly/baseline.py              # Isolation Forest
    agent2_assessment/baseline.py           # Rule-based CVSS+exposure ranker
    agent3_integrity/baseline.py            # Mahalanobis distance threshold
    orchestrator/attack_mapper.py           # ATT&CK ID tagging
  notebooks/
    06_baseline_eda.py                      # charts + metrics_summary.json
  tests/
    test_pipeline.py                        # 6 pytest cases
  data/                                     # generated, gitignored except .gitkeeps
  models/                                   # fitted models (gitignored)
  reports/                                  # metrics + charts (gitignored)
  docs/
    phase02-data-report.md                  # Phase 02 submission (plain-text form)
```

## Cybersecurity framework mapping (Phase 03)

Every detected ATT&CK for ICS technique is enriched with controls from four defensive frameworks. Code: [`agents/orchestrator/framework_mapper.py`](agents/orchestrator/framework_mapper.py).

- **NIST Cybersecurity Framework 2.0** - functions and subcategories (DE.CM-01, PR.AA-01, etc.)
- **IEC 62443-3-3** - System Security Requirements for industrial automation and control systems
- **NIST SP 800-82 Rev. 3** - Guide to Operational Technology Security control sections
- **MITRE D3FEND** - Defensive countermeasure IDs (D3-NTA, D3-MFA, D3-PCSV, etc.)

Every entry in [`reports/phase03/consolidated_alerts.json`](reports/phase03/consolidated_alerts.json) carries the full framework mapping so a warehouse security team can trace alerts to the standards their audits recognize.

## MITRE ATT&CK for ICS techniques covered

| ID | Name | Primary Detector |
|---|---|---|
| T0836 | Modify Parameter | Agent 1 + Agent 3 |
| T0855 | Unauthorized Command Message | Agent 1 + Agent 3 |
| T0832 | Manipulation of View | Agent 3 |
| T0814 | Denial of Service | Agent 1 |
| T0859 | Valid Accounts | Agent 2 (static) |
| T0866 | Exploitation of Remote Services | Agent 1 + Agent 2 |
| T0863 | User Execution | Agent 2 + Agent 3 |

## What is NOT yet in this repo (honest gaps)

- No Factory I/O integration. The synthetic data generator replaces it in Phase 02.
- No OpenPLC runtime connected to a sim.
- No ROS 2 Humble node capturing real robot data.
- Agent 1 and Agent 3 run as Keras neural networks (the operational ITAI 2376 path). Isolation Forest and Mahalanobis remain as Phase 02 unsupervised floors for comparison.
- No orchestrator REST API yet. Attack mapper exists as a Python module. FastAPI wrapper lands in Phase 03.
- No Streamlit operator UI yet. Phase 03.
- Agent 2 uses the 25-advisory fallback dataset when the CISA live feed is unreachable. On a network that allows cisa.gov the live feed replaces it transparently.

## Privacy and ethics

- No PII at any stage. All data is synthetic or public.
- No live attack code outside this repository. Attack traffic stays bounded to the generator.
- Every ATT&CK mapping cites MITRE directly via its real STIX bundle. No invented techniques.
- Academic research only, not production security.

## Roadmap

Done now (ITAI 2376 deep-learning build):
- Keras neural nets for Agent 1 and Agent 3, wired into the orchestrator.
- Agent 2 ranker relabeled with the external CISA KEV catalog (no tautology).
- Unpinned seed so every run reports fresh, honest numbers.

Capstone, next two weeks:
- PLC fusion for Agent 1 without trivial separation (harder synthetic data or the real HAI dataset).
- Sequence models (LSTM / autoencoder) on raw telemetry instead of window aggregates.
- Orchestrator FastAPI service and Streamlit operator UI.
- Red team dry run, final metrics, demo video.

The phase documents under `docs/` describe the earlier tree-model phases, which still run under `make phase03` for comparison.

Full Phase 02 data report: [`docs/phase02-data-report.md`](docs/phase02-data-report.md).

## Team and contributions

- Robert Thompson (Team Lead): system architecture, synthetic data generators, feature-engineering pipelines, the Agent 1 and Agent 3 neural-net detectors, and the orchestrator.
- Nichelle Graf: Dynamic Attack Simulation and Evaluation Module (attack simulator), evaluation methodology, and repository development.
- Emmanuel Ababio: the NLP alert-explanation module (`agents/explainer/`), turning detections into plain-language operator briefs.


License: Academic use. See `LICENSE` for details.
