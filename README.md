# Largest Banks ETL Pipeline

This project is a Python ETL pipeline that extracts information about the world's largest banks by market capitalization, transforms the values into multiple currencies, and loads the processed data into CSV and SQLite database formats.

## Technologies Used

- Python
- Pandas
- NumPy
- BeautifulSoup
- Requests
- SQLite

## Project Structure

```text
largest-banks-etl-pipeline
├── data
│   ├── exchange_rate.csv
│   └── Largest_banks_data.csv
├── database
│   └── Banks.db
├── logs
│   └── code_log.txt
├── src
│   └── banks_project.py
├── README.md
└── requirements.txt