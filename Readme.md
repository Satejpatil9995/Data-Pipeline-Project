# Website Content Pipeline (Airflow-Orchestrated)

## Overview

This project implements an **end-to-end data engineering pipeline** that crawls websites, extracts and structures content, computes basic analytics, and orchestrates the workflow using **Apache Airflow**. The focus is on **pipeline design, reliability, and clarity** rather than advanced scraping techniques.

---

## Business Context

Websites contain valuable information for **search, analytics, and AI systems**, but raw HTML is unstructured and noisy. This pipeline ingests raw HTML, preserves it for traceability, transforms it into standardized records, and produces aggregated metrics for insights.

---

## Architecture & Data Flow

```
Website
  ↓
Crawler (raw HTML + metadata)
  ↓
Extractor (clean text by section)
  ↓
Transformer (standardized records)
  ↓
Aggregator (metrics)
  ↓
Airflow DAG (orchestration)
```

### Data Layers

* **Raw**: Original source data (immutable)
* **Processed**: Cleaned and standardized data
* **Aggregated**: Derived metrics and summaries

---

## Project Structure

```
Projects/
├── Crawler/
│   └── crawl.py
├── Extractor/
│   └── extract.py
├── Transformer/
│   └── transform.py
├── Aggregator/
│   └── aggregate.py
├── Dags/
│   └── website_pipeline_dag.py
└── Data/
    ├── raw/
    ├── processed/
    └── aggregated/
```

---

## Step-by-Step Pipeline

### Step 1: Crawling & Raw Capture

**What**: Fetch homepage HTML and capture metadata (URL, HTTP status, timestamp).

**Why**: Preserve the source of truth and enable reprocessing.

**Output**:

```
Data/raw/<site>/
├── homepage.html
└── metadata.json
```

---

### Step 2: Content Extraction

**What**: Parse HTML and extract readable text into sections: `navbar`, `footer`, `homepage`, `case_study`.

**Why**: Convert noisy HTML into usable text while handling missing sections gracefully.

**Output**:

```
Data/processed/<site>/extracted.json
```

---

### Step 3: Transformation (Standardized Model)

**What**: Convert extracted sections into a uniform record schema.

**Schema**:

```json
{
  "website": "<site>",
  "section": "<section>",
  "content": "<text>",
  "crawl_timestamp": "<ISO-8601>",
  "isActive": true
}
```

**Why**: Ensure consistency for analytics and downstream systems.

**Output**:

```
Data/processed/<site>/transformed.json
```

---

### Step 4: Aggregation & Metrics

**What**: Compute summary metrics:

* Total websites
* Active sections
* Websites with case studies
* Content length by section

**Why**: Produce business-ready insights.

**Output**:

```
Data/aggregated/metrics.json
```

---

## Orchestration with Apache Airflow

### DAG Design

The DAG defines clear task boundaries and dependencies:

```
crawl → extract → transform → aggregate
```

* **Operators**: `BashOperator` to run existing scripts
* **Idempotency**: Safe re-runs overwrite outputs deterministically
* **Retries**: Enabled at DAG level

### Execution Notes (Windows)

Airflow relies on Linux-specific modules (e.g., `pwd`). On **native Windows**, the scheduler/webserver may fail to start. The DAG is **production-ready** and intended to run on **Linux or Docker-based Airflow** environments.

---

## How to Run (Conceptually)

1. Place the DAG under Airflow’s `dags/` directory (or configure `DAGS_FOLDER`).
2. Initialize Airflow DB.
3. Start the scheduler and webserver.
4. Trigger the DAG via UI or CLI.

> Note: Local execution on Windows is optional for this assignment; DAG correctness is the key requirement.

---

## Error Handling & Reliability

* Network errors handled in the crawler with try/except.
* Missing sections handled gracefully during extraction.
* Raw data preserved to allow reprocessing.
* Clear logs at each step.

---

## Scaling Considerations

* Add more websites by parameterizing inputs.
* Parallelize crawling tasks per website in Airflow.
* Store data in cloud object storage (e.g., S3).
* Replace `BashOperator` with `PythonOperator` for tighter integration.

---

## Interview Summary (2 Lines)

> Built a modular website content pipeline with raw/processed/aggregated layers and orchestrated it using an Airflow DAG with clear task dependencies and retries. The design prioritizes data fidelity, reprocessing, and scalability.

---

## License

MIT
