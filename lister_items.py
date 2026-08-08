import requests, os
from dotenv import load_dotenv

load_dotenv("Api-zabbix.env")
ZABBIX_URL = os.getenv("ZABBIX_URL")
ZABBIX_TOKEN = os.getenv("ZABBIX_TOKEN")

headers = {
    "Content-Type": "application/json-rpc",
    "Authorization": f"Bearer {ZABBIX_TOKEN}"
}

payload_hosts = {
    "jsonrpc": "2.0",
    "method": "host.get",
    "params": {"output": ["hostid", "name"]},
    "id": 1
}
response = requests.post(ZABBIX_URL, json=payload_hosts, headers=headers)
hosts = response.json()["result"]

with open("tous_les_items.txt", "w", encoding="utf-8") as f:
    for host in hosts:
        f.write(f"\n=== {host['name']} (hostid: {host['hostid']}) ===\n")

        payload_items = {
            "jsonrpc": "2.0",
            "method": "item.get",
            "params": {
                "output": ["itemid", "name", "key_", "lastvalue"],
                "hostids": host["hostid"]
            },
            "id": 1
        }
        r = requests.post(ZABBIX_URL, json=payload_items, headers=headers)
        items = r.json().get("result", [])

        for item in items:
            f.write(f"ID: {item['itemid']} | Nom: {item['name']} | Cle: {item['key_']} | Derniere valeur: {item['lastvalue']}\n")

print("Termine : tous_les_items.txt")