# Data Pipeline Architecture

This document outlines the data flow and system architecture for the Data Engineer Assessment pipeline.

```mermaid
graph TD
    subgraph Local Environment
        A1[raw_users.csv]
        A2[raw_songs.csv]
        A3[raw_song_plays.csv]
    end

    subgraph Python ETL Pipeline
        B[Pandas Data Cleaning]
        C[SQLAlchemy Connection]
    end

    subgraph Docker Infrastructure
        D[(PostgreSQL 15)]
        E[users table]
        F[songs table]
        G[song_plays table]
    end
    
    subgraph Analysis
        H[SQL Queries & Aggregations]
    end

    A1 --> B
    A2 --> B
    A3 --> B
    
    B -- Drop Nulls, Drop Duplicates, Standardize --> C
    C -- Load via to_sql --> D
    
    D --> E
    D --> F
    D --> G
    
    E --> H
    F --> H
    G --> H
```

### Flow Description
1. **Raw Data:** Mock raw CSV files with intentional missing fields and duplicate rows are stored locally.
2. **Python ETL:** `data_pipeline.py` uses Pandas to read the files, perform data cleaning (dropping duplicates, dropping nulls on critical fields, standardizing text casing), and uses SQLAlchemy to open a connection to the database.
3. **Database:** A PostgreSQL 15 database is hosted inside a Docker container. The cleaned data is written directly into relational tables (`users`, `songs`, `song_plays`).
4. **Analysis:** `queries.sql` contains the SQL logic (JOINs, aggregations, window functions) which are executed against the running database to produce business insights (e.g., top played songs, last played song per user).
