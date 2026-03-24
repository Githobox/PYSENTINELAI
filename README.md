# PySentinel AI 🛡️🤖
> **AI-Powered Network Anomaly Detector** > *Sviluppato con Python, Scikit-Learn e gestito con metodologia Agile/Scrum.*

---

## 🇮🇹 Versione Italiana

### 📝 Descrizione
PySentinel AI è un tool di cybersecurity che utilizza il Machine Learning (Inference Unsupervised) per identificare anomalie nei log di accesso dei server. Il sistema impara il comportamento normale e isola i pattern sospetti, come attacchi Brute Force (molti errori 401) o Directory Scanning (molti errori 404), senza bisogno di regole predefinite.

### 🚀 Funzionalità principali
- **Generazione Log Custom:** Script dedicato per simulare traffico reale e attacchi informatici.
- **AI Core:** Implementazione dell'algoritmo **Isolation Forest** per rilevare outlier.
- **Agile Management:** Progetto pianificato e monitorato su **Jira** con uno Sprint accelerato.
- **Interfaccia Professionale:** Output tabellare colorato nel terminale tramite la libreria `Rich`.

### 🛠️ Tecnologie Utilizzate
- **Linguaggio:** Python 3.12
- **Librerie:** Pandas, Scikit-Learn, Rich
- **Project Management:** Jira Software (Scrum Board)

---

## 🇺🇸 English Version

### 📝 Description
PySentinel AI is a cybersecurity tool that leverages Unsupervised Machine Learning to identify anomalies in server access logs. The system learns normal behavior and isolates suspicious patterns, such as Brute Force attacks (excessive 401 errors) or Directory Scanning (excessive 404 errors), without the need for predefined rules.

### 🚀 Key Features
- **Custom Log Generation:** A dedicated script to simulate real traffic and cyber attacks.
- **AI Core:** Implementation of the **Isolation Forest** algorithm for anomaly detection.
- **Agile Management:** Project planned and tracked on **Jira** using an accelerated Sprint.
- **Professional UI:** Colored terminal output tables using the `Rich` library.

### 🛠️ Tech Stack
- **Language:** Python 3.12
- **Libraries:** Pandas, Scikit-Learn, Rich
- **Project Management:** Jira Software (Scrum Board)

---

## 🏗️ Project Structure / Struttura del Progetto
```text
PySentinelAI/
├── venv/                # Ambiente virtuale / Virtual Environment
├── log_generator.py     # Generatore di log / Log generator
├── analyzer.py          # Analisi dati con Pandas / Data analysis
├── ai_detector.py       # Core AI (Isolation Forest)
├── access.log           # Log grezzi generati / Raw logs
├── features.csv         # Dati pronti per l'AI / Processed data
└── requirements.txt     # Dipendenze / Dependencies

```
## ⚙️ How to run/Come eseguire

- **Clone the repo / Clona il repository:**
git clone [https://github.com/Githobox/PYSENTINELAI.git)
cd PySentinelAI

- **Setup environment / Configura l'ambiente:**
python -m venv venv
.\venv\Scripts\activate

- **Install dependencies / Installa dipendenze:**
pip install -r requirements.txt

- **Run the tools / Avvia i tool in sequenza:**
# 1. Genera i dati simulati / Generate simulated data
python log_generator.py

# 2. Pre-processa i dati con Pandas / Pre-process data
python analyzer.py

# 3. Rileva anomalie con l'AI / Detect anomalies with AI
python ai_detector.py
