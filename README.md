# Iterable IT Support Ops POC

A SaaS provisioning and onboarding tracker demonstrating IT support operations skills relevant to the Iterable Associate IT Support Analyst role.

## Overview

This tool simulates the core operational workflows an IT support analyst handles in a SaaS-first company like Iterable:

- **User provisioning tracker** — track onboarding and offboarding tasks across Okta, Google Workspace, Slack, Jira, and Zoom
- **License audit dashboard** — monitor SaaS seat usage, over-provisioned users, and optimization opportunities
- **IT procedure knowledge base** — a searchable store of common IT procedures and troubleshooting guides
- **Offboarding checklist generator** — produce per-user deprovisioning checklists across all SaaS tools

## Architecture

```
iterable-it-support-ops-poc/
├── app.py               # Main Streamlit dashboard
├── sample_data.py       # Synthetic sample data for demo
├── it_ops.py            # Core IT operations logic
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
```

## Tech Stack

- **Python 3.10+**
- **Streamlit** — interactive dashboard UI
- **pandas** — data manipulation for license and ticket data
- **Rich** — CLI output formatting for procedure lookups

## Setup

```bash
# Clone the repo
git clone https://github.com/nivedithac01/iterable-it-support-ops-poc.git
cd iterable-it-support-ops-poc

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

## Features

### 1. Onboarding / Offboarding Tracker
Track the provisioning status of each new joiner or leaver across all SaaS tools:

| User | Okta | Google Workspace | Slack | Jira | Zoom | Status |
|------|------|-----------------|-------|------|------|--------|
| Alice Brown | Done | Done | Done | Pending | Done | In Progress |
| Bob Smith | Done | Done | Done | Done | Done | Complete |

### 2. License Audit
Identify inactive or over-provisioned SaaS seats across the tool portfolio to support license optimization.

### 3. IT Knowledge Base (CLI)
Search documented IT procedures by keyword:

```bash
python it_ops.py --search "okta password reset"
python it_ops.py --search "slack deprovisioning"
python it_ops.py --checklist "offboard" --user "Alice Brown"
```

### 4. Offboarding Checklist Generator
Produce a structured per-user offboarding checklist:

```
Offboarding checklist for: Alice Brown
[x] Suspend Okta account
[x] Remove from Google Workspace groups
[x] Deactivate Slack account
[x] Revoke Jira access
[x] Remove Zoom license
[ ] Recover company device
[ ] Update IT asset register
```

## Relevance to Iterable IT Support Role

This POC demonstrates:
- **IAM and SaaS administration** — Okta, Google Workspace, Slack, Jira, Zoom provisioning workflows
- **License optimization** — seat audit and over-provisioning detection
- **IT knowledge base** — structured procedure documentation and searchable guides
- **People Operations collaboration** — onboarding/offboarding workflows aligned to HR lifecycle events
- **Python automation** — reducing manual IT effort through scripted workflows

## Author

Niveditha Cherukuri — [LinkedIn](https://www.linkedin.com/in/niveditha-cherukuri-8440033b5) | [GitHub](https://github.com/nivedithac01)
