import requests, os, time
import pandas as pd
import joblib
from datetime import datetime
from dotenv import load_dotenv
from hosts_config import HOSTS

load_dotenv("Api-zabbix.env")
ZABBIX_URL = os.getenv("ZABBIX_URL")
ZABBIX_TOKEN = os.getenv("ZABBIX_TOKEN")
headers = {"Content-Type": "application/json-rpc", "Authorization": f"Bearer {ZABBIX_TOKEN}"}

def get_last_values(items):
    values = {}
    for itemid, (name, htype) in items.items():
        payload = {"jsonrpc": "2.0", "method": "history.get",
            "params": {"output": "extend", "history": htype, "itemids": itemid,
                       "sortfield": "clock", "sortorder": "DESC", "limit": 1}, "id": 1}
        r = requests.post(ZABBIX_URL, json=payload, headers=headers)
        res = r.json().get("result", [])
        values[name] = float(res[0]["value"]) if res else None
    return values

def push_to_zabbix(host_name, flag):
    payload = {"jsonrpc": "2.0", "method": "history.push",
        "params": {"host": host_name, "key": "ia.anomaly.score", "value": flag}, "id": 1}
    return requests.post(ZABBIX_URL, json=payload, headers=headers).json()

def process_host(host_key, config):
    try:
        model = joblib.load(f"modele_isolation_forest_{host_key}.pkl")
        scaler = joblib.load(f"scaler_{host_key}.pkl")
    except FileNotFoundError:
        print(f"[{host_key}] Modele absent, host ignore.")
        return

    values = get_last_values(config["items"])
    if None in values.values():
        print(f"[{host_key}] Host injoignable ou eteint, cycle ignore.")
        return

    print(f"[{host_key}] Valeurs utilisees :")
    for metric, val in values.items():
        print(f"    {metric}: {val}")

    feature_names = [f[0] for f in config["items"].values()]
    X = pd.DataFrame([values])[feature_names]
    X_scaled = scaler.transform(X)

    pred = model.predict(X_scaled)[0]
    score = model.decision_function(X_scaled)[0]
    flag = 1 if pred == -1 else 0

    print(f"[{host_key}] Resultat : {'ANOMALIE' if flag else 'normal'} (score: {score:.4f})")

    result = push_to_zabbix(config["host_name"], flag)
    print(f"[{host_key}] Envoye a Zabbix : {result}")

if __name__ == "__main__":
    while True:
        print(f"--- Cycle {datetime.now()} ---")
        for host_key, config in HOSTS.items():
            process_host(host_key, config)
        print(f"--- Fin de cycle, prochaine verification dans 5 min ---\n")
        time.sleep(30)