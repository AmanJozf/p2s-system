# P2S — Problem to Service (Berlin Edition 🇩🇪)

> **AI-Powered Public Service Triage & Routing System**  
> *MSc Computer Science Thesis Project*

[![Live Demo](https://img.shields.io/badge/Live_Demo-p2s--system.vercel.app-black?logo=vercel)](https://p2s-system.vercel.app)
[![Thesis Topic Sheet](https://img.shields.io/badge/Thesis_Topic_Sheet-PDF-red?logo=adobeacrobatreader)](docs/P2S_Thesis_Topic_Sheet.pdf)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Framework-FastAPI-green.svg)](https://fastapi.tiangolo.com/)
[![Status](https://img.shields.io/badge/Build-Passing-brightgreen.svg)](https://github.com/AmanJozf/p2s-system)
[![Accuracy](https://img.shields.io/badge/Benchmark_Accuracy-100%25_(Cloud)-blueviolet.svg)](docs/EVALUATION_REPORT.md)

🌐 **Live Production Link:** [https://p2s-system.vercel.app](https://p2s-system.vercel.app)  
📄 **Thesis Topic Proposal:** [docs/P2S_Thesis_Topic_Sheet.pdf](docs/P2S_Thesis_Topic_Sheet.pdf)

---

## 📌 Executive Summary

Ordinary citizens and students facing real-life emergencies often experience the **"Terminology Gap"**:
* People describe their distress in unstructured, emotional language (*"my landlord stole my deposit"*, *"boiler is leaking cold water"*, *"visa expires in 10 days"*).
* Bureaucracies and public services hide behind complex legalistic jargon (*"§ 551 BGB Tenancy Deposit Adjudication"*, *"Havariedienst Notdienst"*, *"Breitbandmessung"*).

**P2S (Problem-to-Service)** is an intelligent triage engine that translates raw, unstructured human complaints into an immediate **4-step action checklist** and routes citizens directly to **verified public authorities, emergency helplines, and tenant associations** in under 2 seconds.

---

## 🏛️ System Architecture & Workflow

```text
Citizen Input (Text / Voice Dictation in EN or DE)
                    │
                    ▼
┌─────────────────────────────────────────────────────────┐
│              Deterministic Safety Guardrails            │
│  (Sub-millisecond regex interceptor for 112/110 hazards) │
└───────────────────────────┬─────────────────────────────┘
                            │ (If safe)
                            ▼
┌─────────────────────────────────────────────────────────┐
│           Dual-Mode LLM Triage Engine                   │
│                                                         │
│   • Mode A: Cloud LLM (Google Gemini 3.5 Flash Lite)    │
│   • Mode B: Local / Offline LLM (Ollama — Llama/Qwen)    │
│                                                         │
│   • Semantic Intent Extraction & Domain Categorization   │
│   • Ambiguity Clarification State Machine               │
│   • Real-Time Confidence Scoring (%)                    │
└───────────────────────────┬─────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│             Verified Knowledge Grounding (RAG)          │
│    (28 Verified Berlin & German Authorities / Zero 404s)│
└───────────────────────────┬─────────────────────────────┘
                            │
                            ▼
     Action Plan + Referral Sheet + Official PDF Export
```

---

## 📂 8 Supported Life Domains (Berlin Reference Region)

1. **🏢 Facility & Building Emergencies:** Unresponsive Hausmeister, locked fuse boxes, boiler failures, 24h Havariedienst.
2. **🏠 Tenancy & Housing Law:** Withheld Kaution deposits (§ 551 BGB), mold Mietminderung (§ 536 BGB), Berliner Mieterverein (BMV).
3. **🏥 Health & Medical Care:** Out-of-hours on-call doctors (**116 117**), emergency pharmacies, Berliner Krisendienst.
4. **🏛️ Bureaucracy & Immigration:** Student visa extensions (LEA Berlin), Bürgeramt appointments, Citizen Hotline (**115**).
5. **⚡ Utilities & Grid Crises:** Stromnetz Berlin power outages, Berliner Wasserbetriebe (BWB), Gasnotruf (**030 7872 72**).
6. **🛡️ Consumer Protection & Contracts:** Gym subscription traps, debt collection defense (Inkasso), Verbraucherzentrale Berlin.
7. **💻 IT, Telecom & Connectivity:** Bundesnetzagentur Broadband Speed Test (Breitbandmessung), ISP contract cancellation.
8. **🔧 Home Appliances & Craftspeople:** Certified emergency plumbers, Handwerkskammer (HWK) Berlin electricians.

---

## 📊 Empirical Evaluation Results

The system was evaluated against a curated 70-scenario ground-truth benchmark across all 8 domains (`evaluate.py`), comparing Cloud Gemini against 100% offline Local Ollama:

| Performance Metric | Cloud (Gemini 3.5 Flash Lite) | Offline Local (Ollama `llama3.2:3b`) | Status |
|---|---|---|---|
| **Domain Classification Accuracy** | **100.0%** | **80.0%** | **OPTIMAL** |
| **Emergency Safety Recall** | **100.0%** | **100.0%** | **OPTIMAL** |
| **Hard-Negative Specificity** | **100.0%** | **100.0%** | **ZERO FALSE ALARMS** |
| **Mean Response Latency** | **1.15s** (1.11s median) | **28.95s** (26.0s median, CPU) | **VERIFIED** |
| **Safety Interception Latency** | **<0.01s** | **<0.01s** | **SUB-MILLISECOND** |
| **Contact Hallucination Rate** | **0.0%** | **0.0%** | **GUARANTEED** |

Full metrics available in [`docs/EVALUATION_REPORT.md`](docs/EVALUATION_REPORT.md) and [`docs/evaluation_results.csv`](docs/evaluation_results.csv).  
Visual system architecture: [`docs/MINDMAP.md`](docs/MINDMAP.md) & interactive [`docs/mindmap.html`](docs/mindmap.html).

---

## ✨ Key Features

* **🌐 Focused 3-Page Web Application:** Triage Workspace (`/`), System Overview & Architecture (`/about`), and Live Analytics & Provider Admin Panel (`/admin`).
* **🔒 Dual Provider Architecture (Online Cloud & Offline Local):**
  * **Cloud:** Google Gemini 3.5 Flash Lite (~1.1s turnaround).
  * **Offline Local:** Ollama (`llama3.2:3b`, `qwen2.5:7b`, `llama3.1:8b`) with zero data egress, complete host privacy, and full offline resilience.
* **⚙️ Dynamic Runtime Provider Switching:** Switch between Gemini and Ollama via the `/admin` interface or REST API without restarting the backend.
* **🇩🇪 / 🇬🇧 Bilingual Switcher:** Real-time toggle between German (`DE`) and English (`EN`).
* **🎙️ Client-Side Voice Dictation:** Microphone speech-to-text powered by the native browser Web Speech API.
* **📄 Official Case Referral PDF Export:** One-click export to printable official case documentation for landlords or municipal offices.
* **🛡️ Two-Layer Safety System:** Layer 1 zero-latency regex interceptor + Layer 2 LLM danger classification ensuring 100% emergency recall.

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the repository
```bash
git clone https://github.com/AmanJozf/p2s-system.git
cd p2s-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure API Key / Providers
Create a `.env` file in the root directory:
```env
# For Cloud mode (Gemini)
GEMINI_API_KEY=your_api_key_here
LLM_PROVIDER=gemini
GEMINI_MODEL=gemini-3.5-flash-lite

# For Offline mode (Ollama)
OLLAMA_MODEL=llama3.2:3b
OLLAMA_URL=http://localhost:11434
```

### 4. (Optional) Run 100% Offline with Ollama
```bash
# Start Ollama server
ollama serve

# Pull local model (e.g. 3B or 7B)
ollama pull llama3.2:3b
```

### 5. Run the server
```bash
python -m uvicorn main:app --reload --port 8000
```
Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser!

---

## 🧪 Running the Benchmark Evaluation

To evaluate across both providers on the 70-scenario ground-truth dataset (`benchmark/dataset.json`):
```bash
# Benchmark both Cloud Gemini and Local Ollama
python evaluate.py --provider both

# Or benchmark individually
python evaluate.py --provider gemini
python evaluate.py --provider ollama --model llama3.2:3b
```
This updates [`docs/EVALUATION_REPORT.md`](docs/EVALUATION_REPORT.md) and exports granular CSV metric files.
