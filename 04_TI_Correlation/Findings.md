\## Threat Intelligence Correlation Results



\- Pulled 20 real malicious IPs from AlienVault OTX

\- Correlated threat intel with Elastic SIEM logs (`credential\_hunt` index)

\- Confirmed IOC match:

&nbsp; - IP: 192.168.1.50

&nbsp; - Associated Events: 8 failed login attempts

&nbsp; - Technique: T1110 – Brute Force

\- Priority increased due to external threat confirmation



\## Analyst Action

\- Recommend blocking IP at firewall

\- Investigate affected host WIN-01

\- Monitor for lateral movement attempts



