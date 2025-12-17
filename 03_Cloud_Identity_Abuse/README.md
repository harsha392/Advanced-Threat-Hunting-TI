\# Cloud Identity Abuse Hunt



\## Purpose

Detect unusual activity in cloud environments (Azure AD / AWS CloudTrail).



\## Data Sources

\- Azure AD sign-ins, risky sign-ins

\- AWS CloudTrail logs



\## MITRE ATT\&CK Mapping

\- T1078: Valid Accounts

\- T1110: Brute Force

\- T1098: Account Manipulation



\## Steps

1\. Identify anomalous login locations and times

2\. Detect repeated failed sign-ins or unusual service account usage

3\. Correlate with endpoint alerts for suspicious activity



