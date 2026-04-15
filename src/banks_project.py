import requests
from bs4 import BeautifulSoup
import pandas as pd
import numpy as np
from datetime import datetime
import sqlite3

url = "https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks"
table_attribs = ["Name", "MC_USD_Billion"]
csv_path = "data/exchange_rate.csv"
output_path = "data/Largest_banks_data.csv"
db_name = "database/Banks.db"
table_name = "Largest_banks"
log_file = "logs/code_log.txt"

def log_progress(message):
    timestamp = datetime.now()
    with open(log_file,"a") as file:
        file.write(str(timestamp) + " : " + message + "\n")

def extract(url, table_attribs):

    html_page = requests.get(url).text
    soup = BeautifulSoup(html_page,"lxml")

    tables = soup.find_all("tbody")
    rows = tables[0].find_all("tr")

    data = []

    for row in rows[1:11]:
        col = row.find_all("td")

        if len(col) != 0:
            name = col[1].text.strip()
            market_cap = float(col[2].text.strip())

            data.append([name,market_cap])

    df = pd.DataFrame(data,columns=table_attribs)

    return df

def transform(df,csv_path):

    exchange_rates = pd.read_csv(csv_path)

    rate = exchange_rates.set_index('Currency').to_dict()['Rate']

    df["MC_GBP_Billion"] = [np.round(x*rate["GBP"],2) for x in df["MC_USD_Billion"]]
    df["MC_EUR_Billion"] = [np.round(x*rate["EUR"],2) for x in df["MC_USD_Billion"]]
    df["MC_INR_Billion"] = [np.round(x*rate["INR"],2) for x in df["MC_USD_Billion"]]

    return df

def load_to_csv(df,output_path):
    df.to_csv(output_path,index=False)

def load_to_db(df,connection,table_name):
    df.to_sql(table_name,connection,if_exists='replace',index=False)

def run_query(query,connection):
    print(query)
    output = pd.read_sql(query,connection)
    print(output)

log_progress("Preliminaries complete. Initiating ETL process")

df = extract(url,table_attribs)
print(df)

log_progress("Data extraction complete. Initiating Transformation process")

df = transform(df,csv_path)
print(df)

log_progress("Data transformation complete. Initiating Loading process")

load_to_csv(df,output_path)

log_progress("Data saved to CSV file")

connection = sqlite3.connect(db_name)

log_progress("SQL Connection initiated")

load_to_db(df,connection,table_name)

log_progress("Data loaded to Database as a table, Executing queries")

run_query("SELECT * FROM Largest_banks",connection)

run_query("SELECT AVG(MC_GBP_Billion) FROM Largest_banks",connection)

run_query("SELECT Name FROM Largest_banks LIMIT 5",connection)

log_progress("Process Complete")

connection.close()

log_progress("Server Connection closed")