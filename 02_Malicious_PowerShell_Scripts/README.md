\# Malicious PowerShell \& Script Execution



\## Purpose

Detect suspicious or malicious script execution on endpoints.



\## Data Sources

\- Sysmon / Windows Event Logs 4688

\- Endpoint logs (EDR alerts optional)



\## MITRE ATT\&CK Mapping

\- T1059.001: PowerShell

\- T1086: PowerShell



\## Steps

1\. Detect PowerShell with encoded or obfuscated arguments

2\. Identify unusual script execution paths

3\. Document affected hosts and users



