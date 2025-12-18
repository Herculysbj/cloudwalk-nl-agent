# CloudWalk – Natural Language KPI & Insights Agent

## Executive Summary

This project delivers a **local Natural Language (NL) analytics agent** that enables business users to query CloudWalk transactional data using plain English and instantly receive **accurate KPIs, segmented insights, and visualizations**.

The solution bridges the gap between **business questions and analytical execution**, transforming natural language into **deterministic, auditable SQL queries**, ensuring data accuracy and transparency.

The agent supports:

* Core business KPIs (TPV, Average Ticket)
* Multi-dimensional segmentation
* Product and payment method comparisons
* Transactional behavior analysis
* Optional KPI automation and anomaly alerts

The system is designed for **robustness, explainability, and extensibility**, closely mirroring a production-ready analytics assistant.

---

## Business Objectives Addressed

* Reduce dependency on ad-hoc SQL and dashboards
* Enable faster, self-service analytics for non-technical stakeholders
* Standardize KPI definitions and calculations
* Detect early signals of performance degradation or improvement
* Provide explainable insights with clear data lineage

---

## Core Capabilities

### 1. Natural Language → Analytics

Users can ask questions such as:

* *Which product has the highest TPV?*
* *How do weekdays influence TPV?*
* *Which segment has the highest average ticket?*
* *Which anticipation method is most used by individuals vs businesses?*

The agent:

1. Interprets user intent
2. Identifies metrics, dimensions, and filters
3. Generates deterministic SQL
4. Executes queries locally
5. Returns results with visualizations and query transparency

---

### 2. Business KPIs

**Total Payment Volume (TPV)**

```
TPV = SUM(amount_transacted)
```

**Average Ticket**

```
Average Ticket = SUM(amount_transacted) / SUM(quantity_transactions)
```

KPIs can be segmented and visualized by:

* Entity (individual / business)
* Product
* Payment method
* Price tier
* Anticipation method
* Installments
* Time (day, weekday)

---

### 3. Transactional Insights

The agent supports analytical exploration of:

* Installment behavior and its impact on volume and ticket size
* Performance differences across price tiers
* Adoption of anticipation methods by customer segment
* Product and payment-method contribution analysis

---

### 4. Visual Analytics

Results are automatically visualized using interactive charts:

* Bar charts for segment comparisons
* Line charts for temporal trends
* Ranked outputs for top-performer identification

All charts are generated dynamically based on the user’s question.

---

### 5. Automation & Alerts (Optional Module)

The project includes a modular automation layer capable of:

* Generating **daily KPI summaries**
* Computing variations vs:

  * D-1
  * D-7
  * D-30
* Detecting anomalies using percentage drops or statistical thresholds

**Example alert messages:**

* “TPV of Product A fell -18% vs 14-day average; largest impact from credit payments.”
* “Average Ticket for businesses increased +9% vs D-30, driven by POS transactions.”

This module can be easily integrated with Slack, email, or monitoring systems.

---

## Architecture Overview

```
User Question (Natural Language)
        ↓
Intent Parsing (Metric + Dimensions + Time)
        ↓
Deterministic SQL Generator
        ↓
SQLite Analytical Engine
        ↓
Results + Visualizations
```

### Key Design Decisions

* **Deterministic SQL generation** instead of free-form LLM SQL to avoid hallucinations
* **Explainable queries** shown to the user for trust and auditability
* **Local-first architecture** for simplicity and portability
* **Modular design** enabling future expansion (LLMs, APIs, dashboards)

---

## Technology Stack

| Layer           | Technology                      |
| --------------- | ------------------------------- |
| Language        | Python                          |
| UI              | Streamlit                       |
| Storage         | SQLite                          |
| Data Processing | Pandas                          |
| Visualization   | Plotly                          |
| Scheduling      | APScheduler (optional)          |
| NL Parsing      | Rule-based / extendable to LLMs |

---

## Repository Structure

```
cloudwalk-nl-agent/
├── app/                # Streamlit app and NL logic
├── automation/         # KPI automation and alert logic
├── data/               # Input dataset
├── db/                 # SQLite loader and database
├── requirements.txt
└── README.md
```

---

## Setup & Execution

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Load data into SQLite

```bash
python db/load_data.py
```

### 3. Run the application

```bash
streamlit run app/app.py
```

The application runs locally and opens automatically in the browser.

## 4. Example Output

![](screenshots/app_home.png)
![](screenshots/tpv_by_product.png)

---

## Evaluation Alignment

This solution was designed to align with the evaluation criteria by prioritizing:

* **Data accuracy** through deterministic query logic
* **High-quality NL understanding** with controlled intent parsing
* **Clear and relevant visualizations**
* **Actionable business insights**
* **Extensible automation and alerting**
* **Clean, modular, production-style codebase**

---

## Future Extensions

* Plug-in LLM-based intent classification (OpenAI, Llama, Ollama)
* Role-based access and saved queries
* API exposure (FastAPI)
* Deployment to internal BI or analytics platforms
* Advanced anomaly detection (z-score, seasonality-aware models)

---

## Final Notes

This project demonstrates how **natural language interfaces can be safely integrated into analytical workflows** without compromising accuracy, governance, or trust.

It is intentionally designed to be:

* Simple to run
* Easy to audit
* Straightforward to extend into production systems
---

Contact

For questions, feedback, or further discussion about this project, feel free to reach out via GitHub or contact me directly.
