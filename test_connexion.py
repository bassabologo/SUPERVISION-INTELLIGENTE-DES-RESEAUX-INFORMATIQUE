import requests
import os
from dotenv import load_dotenv

load_dotenv("api-zabbix.env")

ZABBIX_URL = os.getenv("ZABBIX_URL")
ZABBIX_TOKEN = os.getenv("ZABBIX_TOKEN")

headers = {
    "Content-Type": "application/json-rpc",
    "Authorization": f"Bearer {ZABBIX_TOKEN}"
}

payload = {
    "jsonrpc": "2.0",
    "method": "host.get",
    "params": {
        "output": ["hostid", "name"]
    },
    "id": 1
}

response = requests.post(ZABBIX_URL, json=payload, headers=headers)
print(response.status_code)
print(response.json())