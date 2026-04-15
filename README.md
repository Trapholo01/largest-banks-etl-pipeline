![ETL Workflow](https://github.com/Trapholo01/largest-banks-etl-pipeline/actions/workflows/etl.yml/badge.svg)

# Largest Banks ETL Pipeline

## Automation

This project includes a GitHub Actions workflow that can run the ETL pipeline automatically on a schedule or manually on demand.

The workflow:
- installs dependencies
- runs the ETL pipeline
- uploads the generated CSV, database, and log files as workflow artifacts

This demonstrates basic CI/CD and automation practices used in cloud and DevOps environments.

## Technologies Used

- Python
- Pandas
- BeautifulSoup (Web Scraping)
- NumPy
- SQLite
- Requests

## Project Workflow

1. **Extract**
   - Scrapes the list of the world's largest banks from Wikipedia using BeautifulSoup.

2. **Transform**
   - Converts market capitalization values from USD into:
     - GBP
     - EUR
     - INR
   - Uses exchange rate data from a CSV file.

3. **Load**
   - Saves processed data into:
     - CSV file (`Largest_banks_data.csv`)
     - SQLite database (`Banks.db`)

4. **Query**
   - Executes SQL queries to:
     - Display all records
     - Calculate average market capitalization in GBP
     - Show the top 5 banks

5. **Logging**
   - Logs each stage of the ETL process in `code_log.txt`.

## Output Files

- `Largest_banks_data.csv` – Processed dataset
- `Banks.db` – SQLite database storing the processed data
- `code_log.txt` – Execution log of the ETL pipeline

## Key Skills Demonstrated

- Python automation
- Web scraping
- Data transformation
- ETL pipeline development
- SQL database integration
- Data engineering fundamentals

## Author

Thato Rapholo