\# Credential Abuse \& Lateral Movement Hunt



\## Purpose

Detect advanced credential abuse and lateral movement across endpoints and network logs,

and enrich alerts with real threat intelligence from AlienVault OTX.



\## Data Sources

\- Windows Security Event Logs (4624, 4625, 4672)

\- Sysmon logs (process creation, network connections)

\- Network logs (SMB/RDP events)

\- AlienVault OTX threat intelligence (real IOCs)



\## MITRE ATT\&CK Mapping

\- T1078: Valid Accounts

\- T1021: Remote Services

\- T1110: Brute Force

\- T1071: Application Layer Protocol



\## Steps

1\. Identify repeated failed login attempts and unusual successes

2\. Detect host-to-host logins indicating lateral movement

3\. Correlate network traffic patterns with authentication anomalies

4\. Enrich suspicious IPs with real threat intelligence from OTX



