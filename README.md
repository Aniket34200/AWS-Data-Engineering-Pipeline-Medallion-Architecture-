# 🚀 AWS Data Engineering Pipeline (Medallion Architecture)

## 📌 Project Overview

This project implements an end-to-end **data engineering pipeline on AWS** using the **Medallion Architecture (Bronze → Silver → Gold)**.

The pipeline ingests raw CSV data, processes it using **AWS Glue (PySpark)**, and makes it queryable using **AWS Athena**.

---

## 🏗️ Clean Architecture Diagram

```
flowchart 

%% Ingestion
A[Local System - CSV Files] --> B[S3 Bronze Layer]

%% Bronze Layer
B --> C[Glue Crawler - Bronze]
C --> D[Glue Data Catalog - Bronze DB]

%% Silver Processing
D --> E[Glue Job - Bronze to Silver (Transform)]
E --> F[S3 Silver Layer - Parquet]

F --> G[Glue Crawler - Silver]
G --> H[Glue Data Catalog - Silver DB]

%% Gold Processing
H --> I[Glue Job - Silver to Gold]
I --> J[S3 Gold Layer - Parquet]

J --> K[Glue Crawler - Gold]
K --> L[Glue Data Catalog - Gold DB]

%% Query Layer
L --> M[AWS Athena]
```

---

## 🔐 IAM Roles & Permissions

### 🧑‍💻 IAM Role Used

* **Glue Service Role** (e.g., `AWSGlueServiceRole`)

### 🔑 Permissions Included:

* S3 Access:

  * Read from Bronze
  * Write to Silver & Gold
* Glue Permissions:

  * Crawler execution
  * Job execution
  * Data Catalog access
* CloudWatch Logs:

  * Monitor job execution

### 📌 Purpose:

Ensures secure interaction between:

* S3 buckets
* Glue jobs
* Data Catalog

---

## 🥉 Bronze Layer (Raw Data)

### 📂 Storage

* Amazon S3 (Bronze Bucket)

### 📥 Input

* Raw CSV files from local system

### ⚙️ Glue Implementation

* Glue Crawler:

  * Detects schema
  * Uses **CSV Classifier**

### 📊 Output

* Table stored in:

  * Glue Data Catalog (Bronze DB)

---

## 🥈 Silver Layer (Cleaned Data)

### 📂 Storage

* Amazon S3 (Silver Bucket)
* Format: **Parquet**

### ⚙️ Glue Job (PySpark)

* Reads data from Bronze Data Catalog
* Performs:

  * Data cleaning
  * Type casting
  * Deduplication
  * Standardization

### 🔍 Crawler

* Creates table in Silver DB


---

## 🥇 Gold Layer (Business-Ready Data)

### 📂 Storage

* Amazon S3 (Gold Bucket)
* Format: **Parquet**

### ⚙️ Glue Job (PySpark)

* Reads from Silver Layer
* Creates aggregated tables:

### 📊 Example Tables:

* `executive_kpi_summary`
* `customer_segments`
* `daily_sales_summary`
* `product_performance`
* `store_performance`

### 🔍 Crawler

* Registers tables in Gold Data Catalog

---

## 🔎 Query Layer

### 🧠 AWS Athena

* Queries data directly from S3 (Gold Layer)
* Uses Glue Data Catalog metadata
* Serverless and cost-efficient

---

## 🧰 Tech Stack

| Component    | Service            |
| ------------ | ------------------ |
| Storage      | Amazon S3          |
| ETL          | AWS Glue (PySpark) |
| Metadata     | Glue Data Catalog  |
| Query Engine | AWS Athena         |
| Security     | AWS IAM            |

---

## ⚙️ Glue Implementation (Summary)

### Bronze → Silver

* Source: Bronze tables (Glue Catalog)
* Transformations:

  * Cleaning nulls
  * Removing duplicates
  * Formatting columns
* Output: Parquet (Silver S3)

### Silver → Gold

* Source: Silver tables
* Transformations:

  * Aggregations
  * KPI calculations
* Output: Analytical tables (Gold S3)

---

## 🔥 Key Features

* Medallion Architecture (Bronze → Silver → Gold)
* Serverless pipeline (Glue + Athena)
* Optimized storage using Parquet
* Schema management using Glue Catalog
* Secure access via IAM roles

---

## 📌 Key Learnings

* Building scalable data pipelines on AWS
* Working with Glue Crawlers & Jobs
* Using PySpark for ETL
* Designing analytical data models
* Querying data using Athena

---

## 🚀 Future Improvements

* Implement incremental data loading
* Use AWS Step Functions / Airflow for orchestration
* Add data validation checks
* Enable monitoring & alerts

---

## 📎 Conclusion

This project demonstrates a complete **cloud-based data engineering pipeline**, transforming raw data into structured, queryable datasets using AWS-native services.
