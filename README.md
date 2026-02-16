# Acme Security Conversion Modeling (Portfolio)

![CI](https://github.com/solyzak/acme-security-data-science/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Problem Statement
Acme Security is a fictional company operating across the Gulf and Middle East region. This project demonstrates a safe, generic data science workflow to predict whether a customer will convert based on recent engagement signals. All data and logic are synthetic and safe for public use.

## Project Scope (Separate from the Pipeline)
This repo focuses only on data science modeling and analysis. It does not include ETL, warehousing, or production pipeline code.

## Dataset
Synthetic CSV with aggregated customer engagement metrics:
- Geography (country, city)
- Channel and device type
- Recent activity (visits, events, recency)
- Target label `converted` (0/1)

## Workflow
- Load synthetic dataset
- Basic EDA (optional notebook)
- Train a baseline classification model
- Evaluate with accuracy and F1 score

## Technologies Used
- Python 3
- pandas
- scikit-learn

## How to Run Locally
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Train the model: `python src/train.py`

## Safety Note
Everything in this repository is fictional and synthetic. No real company names, schemas, data, or business logic are included.

## What to Verify Before Publishing to GitHub
1. No real company names, client names, or internal project references
2. No real datasets or customer information
3. All sample data is synthetic and non-identifiable
4. No API keys, passwords, or connection strings
5. No internal hostnames, URLs, or file paths
6. No proprietary business logic or calculations that mirror real systems
7. No sensitive data in git history, notebooks, or logs
8. README and docs contain only generic, safe descriptions

## License
MIT
