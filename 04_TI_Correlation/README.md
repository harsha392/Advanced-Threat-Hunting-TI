\# Threat Intelligence Correlation – Real OTX Integration



\## Purpose

This module demonstrates real-world threat intelligence enrichment by integrating 

AlienVault OTX IOCs with Elastic SIEM logs. Analysts can automate IOC matching and 

prioritize alerts for SOC investigation.



\## Workflow

1\. Pull recent malicious IPs from AlienVault OTX.

2\. Search Elastic SIEM logs for IOC matches.

3\. Generate confirmed hits and update findings.



\## Technologies

\- Python 3.x

\- Requests library

\- Elasticsearch Python client

\- AlienVault OTX API

\- Elastic SIEM (winlogbeat/filebeat indexes)



\## Prerequisites

1\. Active AlienVault OTX account and API key

2\. Running Elasticsearch instance

3\. Credentialed access to an index (e.g., `credential\_hunt`)

4\. Python packages:

```bash

pip install requests elasticsearch



