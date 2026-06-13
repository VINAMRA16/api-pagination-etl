# Global CRM Data ETL Pipeline 🌍

A production-grade Python ETL pipeline engineered to simulate deep data extraction from a global CRM system. This architecture harvests, flattens, and securely vaults 1,000+ customer records from a live REST API.

### ⚙️ Architecture & Features
* **Deep Extraction (Pagination):** Engineered a dynamic `while`-loop Harvester to automatically paginate through the target API. Implements stealth rate-limiting protocols (`time.sleep`) to successfully extract massive datasets without triggering server bans.
* **Complex Transformation:** Utilized Python and Pandas to un-nest and flatten chaotic, deeply layered JSON dictionaries into a pristine, structured tabular matrix. Validated and sanitized string casing using Pandas vectorization.
* **Idempotent Loading:** Designed a SQLite Vault utilizing safe UPSERT logic (`ON CONFLICT DO UPDATE`). Anchored by the customer's unique email address, the engine guarantees zero data duplication while dynamically updating changing demographic data on every run.

### 🛠️ Tech Stack
* **Language:** Python 3.x
* **Extraction:** `requests` (REST API Pagination)
* **Transformation:** `pandas` (Nested JSON Flattening)
* **Database Vault:** SQLite3

Engineered by Vinamra | View My Live Architectures & Portfolio