# EcoTrack CLI 

EcoTrack CLI is a lightweight, professional Command Line Interface (CLI) application built with Python to track and analyze daily carbon footprints. This project demonstrates modular software design, rigorous input validation, custom error handling, and data analysis using **Pandas**.

Developed as part of a Python engineering and data science portfolio.

---

## Features

* **Intelligent Input Validation:** Ensures all analytical numeric data inputs are clean, positive numbers before processing.
* **Smart Typo Correction:** Utilizes Python's native `difflib` to match and correct minor user typos against database categories (e.g., "gasline" automatically maps to "gasoline").
* **Automated Data Logging:** Uses the built-in `csv` engine to store historical user activity safely with automatic real-time timestamps (`YYYY-MM-DD`).
* **Data Analytics via Pandas:** Leverages the **Pandas** library to parse raw CSV datasets, perform data aggregations, and compute clean analytical reports inside the terminal.

---

## Project Architecture

The codebase follows a clean, modular structure separating business logic, validation layers, and reporting packages:

```text
Pandas First Project/
│
├── ecotrack/                  # Core logic package
│   ├── __init__.py            # Packages initializer
│   ├── validators.py          # Input constraints & type safety
│   ├── engine.py              # Computational formulas & fuzzy matching
│   └── reporter.py            # Data parsing & analytics using Pandas
│
├── data/                      # Data persistence layer
│   └── carbon_history.csv     # Automatically generated tabular records
│
├── main.py                    # Application gateway / CLI controller
└── README.md                  # Project documentation