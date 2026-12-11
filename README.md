# 🛡️ PhalanxSENTINEL
## AI-Powered Cybersecurity for Robotic Warehouse Operations
### Course Final Project - AI Agent Creation
#### **Developed by Phalanx AI:**  Robert Thompson, Emmanuel Ababio, Nichelle Graf
#### ITAI 2376 - Deep Learning AI  |  Houston City College   |   Fall 2026   |   Professor Viswanatha Rao

 ---

## 🎥 Final Project Demonstration Video

The live demonstration showcases the PhalanxSENTINEL multi-agent cybersecurity system, including threat detection, vulnerability prioritization, agent orchestration, and NLP operator alert explanations.

**Presented by:** Emmanuel Ababio

**[Download Final Project Demonstration Video (MP4 – 352 MB)](https://github.com/Nichelleg/PhalanxSENTINEL_DeepLearning-Final-Project/releases/download/v1.0/FN_DemoVideo_EmmanuelABABIO_PhalanxAI_ITAI2376.mp4)**

The video is hosted under GitHub Releases (v1.0) to accommodate the file size and preserve recording quality.

## Final Project Documents

- [Final Project Report (PDF)](FN_Report_NichelleGraf_PhalanxAI.ITAI2376.pdf)
- [Project Proposal (PDF)](FN_Proposal_RobertThompson_PhalanxAI_ITAI2376.pdf)
- [Nichelle Graf — Contribution and Reflection (PDF)](FN_Contribution-Reflection_NichelleGraf_PhalanxAI_ITAI2376.pdf)
- [Robert Thompson — Reflection (PDF)](RobertThompson_ReflectionJournal.pdf)
- [Emmanuel Ababio — Reflection (PDF)](FN_Reflection_EmanuelABABIO_ITAI2376.pdf)

---

## Project Overview

**PhalanxSENTINEL** is an AI-powered cybersecurity monitoring prototype designed to help protect robotic warehouse environments against network threats, security vulnerabilities, and unauthorized robotic activity.

As warehouses increasingly depend on interconnected robots, industrial control systems, and automated communications, cybersecurity incidents can potentially disrupt operations, compromise equipment integrity, and create physical safety risks.

PhalanxSENTINEL explores how specialized AI detection agents can work together to identify suspicious activity and support cybersecurity monitoring in these environments.

The project combines machine learning, synthetic cybersecurity data, threat simulation, and performance evaluation to investigate the capabilities and limitations of AI-assisted warehouse security.

## Integrated Project Implementation

**Integration completed: December 9, 2026**

PhalanxSENTINEL is an AI-driven cybersecurity prototype designed to explore intelligent threat detection, vulnerability assessment, and robotic integrity monitoring within a simulated operational technology (OT) environment.

The repository brings together two complementary areas of development:

- **Dynamic Attack Simulation and Evaluation:** Simulation notebooks developed to explore cybersecurity scenarios, environmental behavior, and system evaluation.
- **Deep Learning and Agent Architecture:** Machine learning and deep learning implementations, threat intelligence processing, agent orchestration, and operator alert explanations contained within the `phalanx_core/` directory.

### Agent Architecture

| Component | Function | Implementation |
|---|---|---|
| Agent 1 — Anomaly Detection | Identifies abnormal network behavior | Keras neural network |
| Agent 2 — Vulnerability Assessment | Evaluates and prioritizes vulnerabilities | Logistic regression with CISA KEV catalog labels |
| Agent 3 — Robot Integrity Monitoring | Identifies abnormal robotic behavior | Keras neural network |
| Orchestrator | Consolidates agent findings and evaluates detection scores | Multi-agent coordination |
| NLP Alert Explainer | Converts detection results into operator-readable security briefs | Natural language processing |

### Repository Organization

| File or Directory | Description |
|---|---|
| `FN_DynamicAttackSim_*.ipynb` | Dynamic attack simulation and evaluation notebook |
| `FN_PhalanxSENTINEL_PhalanxAI_ITAI2376.ipynb` | Main project notebook |
| `FN_WorkingExample_PhalanxAI_ITAI2376.ipynb` | Working pipeline example |
| `FN_Contribution-Reflection_*.pdf` | Individual project contribution and reflection documentation |
| `requirements.txt` | Dependencies for the original simulation and evaluation components |
| `phalanx_core/` | Integrated agent and deep learning implementation |

### Phalanx Core Components

| Directory | Purpose |
|---|---|
| `phalanx_core/agents/` | Agent implementations, detection models, orchestration, and alert explanation |
| `phalanx_core/collectors/` | Data acquisition and synthetic data generation |
| `phalanx_core/data/` | Data resources and cybersecurity threat intelligence |
| `phalanx_core/docs/` | Technical documentation and implementation reports |
| `phalanx_core/experiments/` | Experimental evaluation, demonstrations, and optimization |
| `phalanx_core/models/` | Directory designated for model artifacts |
| `phalanx_core/notebooks/` | Supporting deep learning notebooks |
| `phalanx_core/pipeline/` | Data cleaning, feature engineering, and dataset preparation |
| `phalanx_core/reports/` | Performance metrics, confusion matrices, and experimental results |
| `phalanx_core/tests/` | Automated software tests |

### Installation and Execution

The simulation notebooks and core implementation maintain separate dependency requirements.

For the original simulation components, refer to the installation instructions in this README and the root `requirements.txt` file.

For the integrated deep learning implementation, refer to:

- [Phalanx Core Documentation](phalanx_core/README.md)
- [Core Dependencies](phalanx_core/requirements.txt)
- [Deep Learning Notebook](phalanx_core/notebooks/PhalanxSENTINEL_DeepLearning_ITAI2376.ipynb)
- [Evaluation Reports](phalanx_core/reports/)
- [Automated Tests](phalanx_core/tests/)

The core implementation includes a Makefile supporting environment setup, model development, and testing. Refer to the core documentation for platform-specific execution requirements.

### Collaborative Development and Repository Integration

The deep learning implementation was incorporated into the existing PhalanxSENTINEL repository through a Git bundle and controlled branch merge.

The integration process preserved the existing simulation notebooks, original project documentation, dependency files, and individual developer commit history.

- Integrated branch: `add-deep-learning-models`
- Integration commit: `8ed3809`
- Repository integration: Nichelle Graf

### Project Status and Limitations

PhalanxSENTINEL is an educational cybersecurity research prototype and is not intended for production deployment.

The repository contains simulation materials, trained-model development code, recorded evaluation results, supporting documentation, and automated testing resources.

Repository integration has been completed successfully. End-to-end interoperability and independent functional validation of the combined components remain separate evaluation activities.

---

## Dynamic Threat Simulation and Evaluation

An important part of developing PhalanxSENTINEL is determining how effectively its detection models recognize simulated cybersecurity threats.

The project includes an interactive **Dynamic Threat Simulation and Detection Evaluation** notebook developed by Nichelle Graf.

This testing environment allows users to generate new synthetic cybersecurity scenarios and evaluate existing trained detection models without modifying their underlying architectures.

### Supported Simulations

**Network Security Testing — Agent 1**
- Gradual DoS attacks
- Sudden DoS attacks
- Configurable attack duration and intensity
- Adjustable detection thresholds

**Robot Integrity Testing — Agent 3**
- T0855 unauthorized command simulations
- Simulated abnormal robot movement
- Unauthorized command-source activity
- Configurable attack timing and intensity

### Interactive Testing Capabilities

Users can configure simulation parameters through an interactive interface, including:

- Detection agent and attack type
- Simulation duration
- Attack start and end times
- Attack intensity
- Random seed
- Detection threshold

Each simulation generates synthetic observations, processes them through the appropriate feature-engineering pipeline, and evaluates the selected detection model.

### Performance Evaluation

Detection performance is measured using:

| Metric | Purpose |
|---|---|
| Precision | Measures the proportion of alerts that correctly identify attacks |
| Recall | Measures the proportion of actual attacks detected |
| F1 Score | Balances precision and recall |
| False-Positive Rate | Measures incorrect alerts during normal activity |
| Miss Rate | Measures attacks that remain undetected |
| Confusion Matrix | Summarizes correct and incorrect classifications |

Detection timelines and visualizations help illustrate how model behavior changes under different simulated threat conditions.

Initial experiments have demonstrated successful dynamic scenario generation and evaluation for Agents 1 and 3. Further validation is necessary before drawing conclusions about real-world cybersecurity performance.

---

## Technologies and Development Tools

The project currently uses or evaluates the following technologies:

| Technology | Application |
|---|---|
| Python | Simulation, data processing, and evaluation |
| Google Colab / Jupyter Notebook | Development and interactive experimentation |
| NumPy | Synthetic data generation and numerical operations |
| Pandas | Data preparation and analysis |
| Scikit-learn | Machine learning evaluation and classification metrics |
| XGBoost | Classical network anomaly detector |
| Random Forest | Classical robot integrity detector |
| TensorFlow / Keras | Deep-learning network and robot-integrity detectors |
| Hugging Face Transformers | Optional language-model path for operator alert explanations |
| Matplotlib | Detection timelines and performance visualization |
| ipywidgets | Interactive simulation controls |
| GitHub | Version control and project documentation |

---

## Repository Organization

The repository combines the original threat simulation and evaluation
components with the integrated deep learning and multi-agent architecture.

```text
PhalanxSENTINEL_DeepLearning-Final-Project/
│
├── README.md
├── requirements.txt
│
├── FN_Contribution-Reflection_NichelleGraf_*.pdf
├── FN_DynamicAttackSim_NichelleGraf_*.ipynb
├── FN_PhalanxSENTINEL_PhalanxAI_ITAI2376.ipynb
├── FN_WorkingExample_PhalanxAI_ITAI2376.ipynb
│
└── phalanx_core/
    ├── README.md
    ├── requirements.txt
    ├── Makefile
    ├── LICENSE
    ├── config.yaml
    │
    ├── agents/
    │   ├── agent1_anomaly/
    │   ├── agent2_assessment/
    │   ├── agent3_integrity/
    │   ├── explainer/
    │   └── orchestrator/
    │
    ├── collectors/
    ├── data/
    │   ├── processed/
    │   ├── raw/
    │   └── threat/
    │
    ├── docs/
    ├── experiments/
    ├── models/
    ├── notebooks/
    ├── pipeline/
    ├── reports/
    └── tests/
```

The root-level notebooks provide simulation, evaluation, and working
implementation examples. The `phalanx_core/` directory contains the
integrated agent architecture, machine learning and deep learning
implementations, data processing pipelines, technical documentation,
evaluation results, and automated testing resources.

Separate dependency files are maintained for the simulation environment
and the core implementation.

For additional implementation details, see the
[Phalanx Core README](phalanx_core/README.md).

---

## Development and Execution

The dynamic simulation notebook is designed to execute in Google Colab.

The evaluation notebook uses existing detection models and feature-engineering pipelines developed separately for a related robotic warehouse cybersecurity capstone project.

These source components are maintained independently from this Deep Learning final project.

### Installing Dependencies

The Python dependencies required by the Dynamic Attack Simulation
and Evaluation Module are listed in `requirements.txt`.

To install them, run:

    pip install -r requirements.txt

The notebook is designed for Google Colab and also retrieves
the existing TerraGuard source code required for model integration.

### Running the Simulation Notebook

1. Open the notebook in Google Colab.
2. Execute the notebook cells sequentially to initialize the environment and required dependencies.
3. Generate the synthetic datasets and prepare the detection models.
4. Execute the evaluation experiments.
5. Navigate to the interactive simulation section.
6. Select an agent and configure a new threat scenario.
7. Click **RUN SIMULATION** to generate and evaluate the selected scenario.

The notebook includes documentation, evaluation metrics, and visualizations to support interpretation of the results.

**Note:** Initial setup may require generating synthetic datasets and training detection models before interactive testing can begin.

---

## Evaluation Objectives

The project aims to investigate the following questions:

1. Can AI-based detection models identify simulated cybersecurity threats affecting robotic warehouse operations?
2. How effectively can the models distinguish malicious activity from normal network and robotic behavior?
3. How do changing attack characteristics influence detection performance?
4. What trade-offs exist between successful threat detection and false-positive alerts?
5. How can controlled simulation and quantitative evaluation support the development of more reliable cybersecurity monitoring systems?

These questions guide the project's experimental design and performance evaluation strategy.

---

## Project Scope and Limitations

PhalanxSENTINEL is an academic research and prototype development project.

Current testing uses synthetic network and robot telemetry rather than live industrial systems.

The simulation environment evaluates model predictions under controlled conditions and does not provide autonomous cybersecurity intervention or physical robot control.

The project does not currently establish operational readiness, real-world detection reliability, or compliance with industrial cybersecurity standards.

Additional validation, system integration, and security testing would be required before any commercial deployment.

---

## Development Team

**Phalanx AI**  
Houston City College  
ITAI 2376 — Deep Learning  
Fall 2026

**Documented Team Contributions:**

- **Robert Thompson** — Core System Architecture, Multi-Agent System Development, Machine Learning and Deep Learning Model Implementation, Data Processing Pipelines, Threat Intelligence Integration, Agent Orchestration, NLP Alert Explanation, Model Performance Evaluation, and Technical Documentation.

- **Emmanuel Ababio** — NLP alert-explanation module, turning detections into plain-language operator briefs with severity and recommended controls; live demonstration video.

- **Nichelle Graf** — Dynamic Threat Simulation, Detection Evaluation, Interactive Testing, Evaluation Methodology, Jupyter Notebook Adaptation, Git Repository Management, Core System Repository Integration, Version Control, and Project Documentation.

---

## Academic Project Statement

PhalanxSENTINEL is being developed as part of the Fall 2026 Deep Learning course at Houston City College.

The project investigates applications of artificial intelligence and machine learning to cybersecurity challenges involving automated warehouse environments.

The current implementation is intended for educational research, simulation, and demonstration purposes.
