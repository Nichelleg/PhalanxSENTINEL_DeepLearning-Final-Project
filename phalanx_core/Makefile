# PhalanxSENTINEL - ITAI 2376 Deep Learning final - Make targets
# Team Phalanx: Robert Thompson, Olis Bahari, Njeh Ababio, Nichelle Graf
.PHONY: setup fetch data baseline eda clean-all test all phase03 \
        dl-data dl-agents dl demo

PYTHON ?= python3
PYRUN ?= PYTHONPATH=. $(PYTHON)

setup:
	$(PYTHON) -m pip install -r requirements.txt

fetch:
	$(PYTHON) collectors/fetch_attack.py
	$(PYTHON) collectors/fetch_cisa.py

generate:
	$(PYTHON) collectors/generate_synthetic.py

data: fetch generate
	$(PYTHON) pipeline/clean.py
	$(PYTHON) pipeline/features.py
	$(PYTHON) pipeline/split.py

baseline:
	$(PYTHON) agents/agent1_anomaly/baseline.py
	$(PYTHON) agents/agent2_assessment/baseline.py
	$(PYTHON) agents/agent3_integrity/baseline.py

eda:
	$(PYTHON) notebooks/06_baseline_eda.py

# ---- Deep-learning operational path (ITAI 2376) ----
# Builds realistic data, trains the Agent 1 and Agent 3 neural nets, the KEV
# Agent 2 ranker, and runs the orchestrator that actually loads all three.
dl-data: fetch
	$(PYRUN) collectors/generate_synthetic_realistic.py
	$(PYTHON) pipeline/clean.py
	$(PYTHON) pipeline/features.py
	$(PYRUN) pipeline/features_augmented.py
	$(PYTHON) pipeline/split.py
	$(PYRUN) pipeline/split_augmented.py
	$(PYTHON) collectors/fetch_kev.py

dl-agents:
	$(PYRUN) agents/agent1_anomaly/dl_detector.py
	$(PYRUN) agents/agent3_integrity/dl_detector.py
	$(PYRUN) agents/agent2_assessment/phase03_kev.py

dl: dl-data dl-agents
	$(PYRUN) agents/orchestrator/phase03_pipeline.py
	$(PYRUN) agents/explainer/explain_alerts.py

explain:
	$(PYRUN) agents/explainer/explain_alerts.py

demo:
	$(PYRUN) experiments/demo.py

# ---- Tree/statistical models (kept for the Capstone comparison) ----
phase03:
	$(PYRUN) agents/agent1_anomaly/phase03_supervised.py
	$(PYRUN) agents/agent3_integrity/phase03_supervised.py
	$(PYRUN) agents/agent2_assessment/phase03_learned.py
	$(PYRUN) -c "from experiments.tracker import consolidate; consolidate()"

multi-seed:
	$(PYRUN) experiments/multi_seed_eval.py --n-seeds 10

test:
	$(PYRUN) -m pytest tests/ -v

all: data baseline eda dl

clean-all:
	rm -rf data/raw/*.parquet data/processed/*.parquet data/processed/*.csv
	rm -rf data/processed/*.json data/threat/attack/*.json data/threat/cisa/*.json
	rm -rf data/threat/cisa/*.csv models/*.joblib models/*.keras reports/*.json reports/*.csv reports/*.png
	rm -rf reports/phase03/*.json reports/phase03/*.png reports/phase03/*.csv
	rm -rf reports/phase03/experiments/*.json
