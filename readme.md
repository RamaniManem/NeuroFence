
# NeuroFence
### LLM Weight Poisoning & Backdoor Scanner

**Domain:** AI Security (SecOps) / Model Forensics

## 1. Project Overview

NeuroFence is an offline AI security and model-forensics application designed to inspect locally stored Large Language Models (LLMs) for suspicious neuron activation patterns and potential backdoor behavior.

The system combines secure model loading, adversarial prompt testing, activation tracking, anomaly detection, and desktop-based visualization.

This project is intended for defensive security research and controlled testing using synthetic or authorized models.

## 2. Project Objectives

- Load compatible local LLM models in a controlled environment.
- Generate normal, random, edge-case, and controlled trigger prompts.
- Capture internal Transformer layer activations using PyTorch hooks.
- Compare baseline and trigger-related activation patterns.
- Identify potentially suspicious neuron activation behavior.
- Visualize results through an offline desktop application.
- Generate PDF forensic reports.

## 3. Project Modules

### Module 1: Secure Model Sandbox & Activation Tracker
Responsible for:
- Local model loading and security checks.
- PyTorch and Hugging Face integration.
- Transformer hidden-layer activation tracking.
- PyTorch forward hooks.
- Activation data export.

### Module 2: Adversarial Fuzzer & Detection Engine
Responsible for:
- Adversarial prompt generation.
- Random and edge-case prompt testing.
- Controlled trigger-word testing.
- Activation pattern comparison.
- Anomaly detection and scoring.

### Module 3: Forensic Desktop Application & Integration
Responsible for:
- PyQt6 desktop application.
- Model selection and scan interface.
- Neuron activation heatmaps.
- Integration of Module 1 and Module 2.
- PDF security report generation.
- Final application testing.

## 4. Technology Stack

- Python
- PyTorch
- Hugging Face Transformers
- Safetensors
- NumPy
- Pandas
- PyQt6
- Matplotlib
- ReportLab
- Git and GitHub
- Visual Studio Code

## 5. Project Structure

```text
NeuroFence/
├── module1_sandbox/
├── module2_detection/
├── module3_desktop/
├── shared/
├── data/
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Development Roadmap

| Timeline | Development Goal |
|---|---|
| Week 1 | Model sandbox, activation hooks, desktop initialization |
| Week 2 | Adversarial fuzzer and neuron visualization |
| Week 3 | Controlled backdoor testing and detection logic |
| Week 4 | PDF reporting, integration and refinement |
| Final Review | Complete offline forensic desktop application |

## 7. Safety and Scope

NeuroFence is a defensive model-forensics prototype.

- Use authorized local models and controlled test models.
- Do not execute untrusted remote model code.
- Treat downloaded model files as untrusted inputs.
- Do not include private or confidential prompts in test datasets.
- Generated results are indicators for investigation, not proof of malicious behavior.

## 8. Current Development Status

Project initialization and three-module architecture.

Further implementation will be completed progressively during the four-week development period.

---

**Project:** NeuroFence  
**Organization:** Infotact Solutions  
**Domain:** AI Security / Model Forensics
