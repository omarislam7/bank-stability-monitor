# This python code downloads and saves the csv file needed 
# for this project from the API


import pandas as pd
import requests

all_batches = []
offset = 0
fields = "CERT,REPDTE,NAME,ASSET,DEP,ROA,ROE,NETINC,EQTOT,RBC1AAJ,NCLNLSR,LNLSDEPR"

while True:
    url = f"https://api.fdic.gov/banks/financials?fields={fields}&filters=REPDTE:[20100101 TO 20241231]&limit=1000&offset={offset}"    
    response = requests.get(url)
    data = response.json()

    batch_df = pd.DataFrame([record["data"] for record in data["data"]])
    if batch_df.empty:
        break

    all_batches.append(batch_df)
    offset += 1000

data_df = pd.concat(all_batches, ignore_index=True)
print("Records:", len(data_df))
print("Banks:", data_df["CERT"].nunique())
data_df.to_csv("data/fdic_financials_updated.csv", index=False)
print("CSV saved")