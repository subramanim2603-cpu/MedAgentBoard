# MedAgentBoard Project Overview

## 1. Project Introduction
**MedAgentBoard** (Medical Agent Dashboard) is an advanced, high-fidelity AI framework designed for clinical decision support through multi-agent collaboration and offline medical knowledge. Unlike standard medical LLM tools, MedAgentBoard is built to be **fully privacy-preserving** and **expert-level**, capable of complex reasoning for Electronic Health Record (EHR) analytics and medical image diagnostics without relying on external API dependencies.

---

## 2. Existing System Architecture
The current system consists of two specialized layers that operate in tandem to provide a complete AI clinical experience:

### A. High-Fidelity Offline Dashboard (`app.py` & `/website`)
*   **Premium Interactive UI**: A dark-themed, glassmorphism-based medical dashboard built for intuitive clinical use.
*   **Symptom Scoring Engine**: A local reasoning engine that performs clinical analysis across major fields (Cardiology, Neurology, Pulmonology, Gastroenterology, and Orthopedics) using an internal medical knowledge base.
*   **Vision Verification Module**: Specialized recognition of high-priority clinical images, including:
    *   **Orthopedic Hardware**: Post-surgical hip fixation (DHS).
    *   **Trauma Analysis**: Compound fractures (tibial, phalangeal).
    *   **Radiological Benchmarking**: Normal chest X-ray screening.

### B. Multi-Agent EHR Framework (`medagentboard/ehr/`)
*   **Multi-Disciplinary Team (MDT)**: A sophisticated agent architecture that simulates a team of specialist doctors (Critical Care, Internal Medicine, Emergency Medicine) collaborating via a "Coordinator" (Meta Agent).
*   **Consensus Mechanism**: Implements a multi-round "debate and synthesis" logic where specialists review time-series patient data, the coordinator synthesizes a report, and specialists can then disagree or offer rebuttals until a final clinical consensus is reached.
*   **Predictive Analytics**: Specifically optimized for predicting:
    *   **In-Hospital Mortality** from raw EHR patient data.
    *   **30-Day Readmission Risk** post-discharge.

---

## 3. Project Objectives
*   **Privacy-First Diagnostics**: To enable expert-level AI clinical reasoning in hospital environments where cloud-based data sharing is restricted due to HIPAA or local regulations.
*   **Expert Consensus Modeling**: To simulate and study how multi-agent collaboration improves diagnostic accuracy and mitigates AI "hallucination" in sensitive medical settings.
*   **Clinical Benchmarking**: To provide a standardized platform (MedQA, EHR domains) for evaluating how multi-agent structures improve performance over single-agent medical models.
*   **Interactive Simulation**: To bridge the gap between complex backend multi-agent logic and front-line healthcare workers through a premium, user-friendly interface.

---

## 4. Key Results to Date
*   **Robust Offline Engine**: Developed a rule-based medical reasoning engine that simulates LLM-like outputs for local testing, ensuring zero-latency and 0% external data leakage.
*   **MDT Framework Maturity**: Fully implemented the multi-agent consultation cycle with automated JSON processing and robust rate-limiting recovery for large-scale clinical benchmarking.
*   **Benchmarking Deployment**: Successfully integrated the `mimic-iv` dataset for mortality and readmission evaluation tasks, providing structured metrics for AI clinical performance.
