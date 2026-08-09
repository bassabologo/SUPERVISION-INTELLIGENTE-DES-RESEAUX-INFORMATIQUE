import requests, os, sys
import pandas as pd
from datetime import datetime, timedelta
from dotenv import load_dotenv
from hosts_config import HOSTS

load_dotenv("Api-zabbix.env")
ZABBIX_URL = os.getenv("ZABBIX_URL")
ZABBIX_TOKEN = os.getenv("ZABBIX_TOKEN")
headers = {"Content-Type": "application/json-rpc", "Authorization": f"Bearer {ZABBIX_TOKEN}"}

host_key = sys.argv[1]
config = HOSTS[host_key]
time_till = int(datetime.now().timestamp())
time_from = int((datetime.now() - timedelta(days=3)).timestamp())
all_data = []

for itemid, (name, htype) in config["items"].items():
    payload = {"jsonrpc": "2.0", "method": "history.get",
        "params": {"output": "extend", "history": htype, "itemids": itemid,
                   "time_from": time_from, "time_till": time_till,
                   "sortfield": "clock", "sortorder": "ASC"}, "id": 1}
    r = requests.post(ZABBIX_URL, json=payload, headers=headers)
    result = r.json().get("result", [])
    print(f"{name}: {len(result)} points")
    for p in result:
        all_data.append({"timestamp": int(p["clock"]), "metric": name, "value": float(p["value"])})

df = pd.DataFrame(all_data)
df.to_csv(f"donnees_brutes_{host_key}.csv", index=False)
print(f"Sauvegarde: donnees_brutes_{host_key}.csv")