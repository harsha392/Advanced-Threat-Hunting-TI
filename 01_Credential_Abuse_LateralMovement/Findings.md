\## Credential Abuse \& Lateral Movement Findings



\- 'John.Doe' had 6 failed logins from 192.168.1.50 within 1 hour

\- Admin account logged in from unusual external IP 203.0.113.5

\- Lateral movement detected: WIN-02 (4 logins)

\- Real threat intelligence enrichment via OTX:

&nbsp; - IP 192.168.1.50 confirmed as malicious by AlienVault OTX

&nbsp; - Associated Events: 6 failed login attempts

&nbsp; - Technique: T1110 – Brute Force

\- Priority increased due to external threat confirmation



\## Analyst Action

\- Recommend blocking confirmed malicious IPs at firewall

\- Investigate affected host WIN-01

\- Monitor for lateral movement attempts



