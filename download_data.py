from pathlib import Path
from urllib.request import urlretrieve
import pandas as pd
url = "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv"
p = Path(__file__).resolve().parent / "data/Telco-Customer-Churn.csv"
p.parent.mkdir(exist_ok=True)
tmp = p.with_suffix(".tmp")
try:
    urlretrieve(url, tmp)
    df = pd.read_csv(tmp)
    assert {"customerID", "Churn", "tenure", "TotalCharges"}.issubset(df.columns)
    tmp.replace(p)
    print(f"Downloaded {len(df)} rows")
finally:
    tmp.unlink(missing_ok=True)
