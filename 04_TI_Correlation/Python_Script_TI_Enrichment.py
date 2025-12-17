import requests
from elasticsearch import Elasticsearch

# -------------------------------
# CONFIG
# -------------------------------
OTX_API_KEY = "PASTE_YOUR_OTX_API_KEY_HERE"  # Replace with your real OTX key
ELASTIC_URL = "http://localhost:9200"
ELASTIC_INDEX = "credential_hunt"

HEADERS = {
    "X-OTX-API-KEY": OTX_API_KEY
}

# -------------------------------
# CONNECT TO ELASTIC
# -------------------------------
es = Elasticsearch(ELASTIC_URL)

# -------------------------------
# STEP 1: GET RECENT MALICIOUS IPs FROM OTX
# -------------------------------
def get_otx_ips(limit=20):
    url = "https://otx.alienvault.com/api/v1/indicators/export"
    params = {"type": "IPv4", "limit": limit}
    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()
    iocs = response.text.splitlines()
    return iocs

# -------------------------------
# STEP 2: SEARCH ELASTIC FOR IOC MATCHES
# -------------------------------
def search_elastic_for_ip(ip):
    query = {
        "query": {
            "match": {
                "source.ip": ip
            }
        }
    }
    results = es.search(index=ELASTIC_INDEX, body=query)
    return results["hits"]["hits"]

# -------------------------------
# MAIN WORKFLOW
# -------------------------------
print("[+] Pulling threat intel from AlienVault OTX...")
otx_ips = get_otx_ips(limit=20)
print(f"[+] Retrieved {len(otx_ips)} IOCs")

confirmed_hits = []

for ip in otx_ips:
    hits = search_elastic_for_ip(ip)
    if hits:
        print(f"[!!!] MATCH FOUND: {ip}")
        confirmed_hits.append({
            "ip": ip,
            "hits": hits
        })

# -------------------------------
# OUTPUT RESULTS
# -------------------------------
print("\n=== CONFIRMED THREAT INTEL MATCHES ===")
for match in confirmed_hits:
    print(f"IP: {match['ip']} | Events: {len(match['hits'])}")

print("\n[+] Threat intelligence correlation completed.")
