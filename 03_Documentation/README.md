# Data Engineer Practical Assessment

This repository contains the completed Data Engineer Practical Assessment. It demonstrates the ability to set up a relational database, perform ETL operations using Python/Pandas, and query the data using standard and advanced SQL.

## Directory Structure

- `01_GitHub_Links.txt`: Contains the link to this public repository.
- `02_Screenshots/`: Contains execution proofs (queries, pipeline runs).
- `03_Documentation/`: Contains this README file.
- `04_Architecture/`: Contains pipeline/data-flow diagrams.
- `05_Source_Code/`: Contains the core codebase, SQL scripts, Python ETL, and Docker configuration.

## Prerequisites
- **Docker & Docker Compose** (to run the PostgreSQL database locally)
- **Python 3.8+** (to run the ETL pipeline)

## Setup Instructions

### 1. Database Setup
A local PostgreSQL database is provisioned using Docker.
1. Navigate to the `05_Source_Code` directory.
2. Run the following command to start the database in the background:
   ```bash
   docker compose up -d
   ```
   *This provisions a PostgreSQL 15 instance on port `5432` with username `admin`, password `adminpassword`, and database name `data_eng_db`.*

### 2. Python Data Cleaning & Loading (ETL)
The Python script `data_pipeline.py` reads the raw mock CSV data, cleans it (removes duplicates and nulls, standardizes formats), and loads it into the database.

1. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
2. Execute the ETL pipeline:
   ```bash
   python data_pipeline.py
   ```
   *The console output will display a summary of the cleaning actions taken (initial vs. final row counts, duplicates removed).*

### 3. SQL Querying
The file `queries.sql` contains the SQL queries required for Task 2.
- Execute these queries against the `data_eng_db` database using your preferred SQL client (e.g., DBeaver, pgAdmin, or `psql`).
- The queries demonstrate:
  - Basic JOIN operations across the `users`, `songs`, and `song_plays` tables.
  - Aggregation queries for calculating total plays and top songs.
  - Window functions (`ROW_NUMBER()`) to find each user's most recently played song.

*Screenshots of the SQL query results are available in the `02_Screenshots` directory.*
