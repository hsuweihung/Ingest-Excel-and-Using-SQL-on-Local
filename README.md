# Ingest-Excel-and-Using-SQL-on-Local

This repository provides a simple workflow to ingest multiple Excel files into a DuckDB database and query them using SQL.  
No database server is required. DuckDB runs directly on a local `.duckdb` file.

## Project Files

- ingest.py — Ingest Excel files into a DuckDB database
- sql_console.py — Interactive SQL console for querying the database

## Execution Steps
Step 1 — Configure ingest.py
- Open ingest.py and update the necessary variables

Step 2 — Run ingest.py (must be done first)
- Open a terminal in the project folder and run: python ingest.py

Step 3 — Configure sql_console.py
- Open sql_console.py and make sure the database path is exactly the same as in ingest.py

Step 4 — Start the SQL Console
- Open a terminal in the project folder and run: python sql_console.py

Step 5 — Run SQL Queries
- At the SQL> prompt, enter complete SQL statements

## Summary
1. Configure ingest.py
2. Run: python ingest.py
3. Configure sql_console.py
4. Run: python sql_console.py
5. Query data using SQL

---

## Requirements

- Python 3.9+
- Python package: `duckdb`

Install dependency (once):

```bash
pip install duckdb