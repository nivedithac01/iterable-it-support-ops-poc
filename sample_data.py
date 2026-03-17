"""
sample_data.py — Synthetic IT operations data for the Iterable IT Support Ops POC.

Simulates real-world SaaS provisioning state, license usage, and support ticket data
for an IT support analyst working in a SaaS-first company environment.
"""

import pandas as pd

# --- Onboarding / Offboarding tracker data ---
onboarding_records = [
    {
        "name": "Alice Brown", "department": "Engineering", "start_date": "2026-03-17",
        "event": "onboarding",
        "okta": "Done", "google_workspace": "Done", "slack": "Done",
        "jira": "Pending", "zoom": "Done", "laptop_issued": "Done",
        "status": "In Progress", "notes": "Jira license pending approval"
    },
    {
        "name": "Bob Smith", "department": "Sales", "start_date": "2026-03-10",
        "event": "onboarding",
        "okta": "Done", "google_workspace": "Done", "slack": "Done",
        "jira": "Done", "zoom": "Done", "laptop_issued": "Done",
        "status": "Complete", "notes": ""
    },
    {
        "name": "Carol Jones", "department": "Marketing", "start_date": "2026-03-05",
        "event": "onboarding",
        "okta": "Done", "google_workspace": "Done", "slack": "Done",
        "jira": "Done", "zoom": "Done", "laptop_issued": "Done",
        "status": "Complete", "notes": ""
    },
    {
        "name": "David Lee", "department": "Finance", "start_date": "2026-03-20",
        "event": "onboarding",
        "okta": "Pending", "google_workspace": "Pending", "slack": "Pending",
        "jira": "Pending", "zoom": "Pending", "laptop_issued": "Ordered",
        "status": "Pending", "notes": "Not started yet - start date upcoming"
    },
    {
        "name": "Emma Wilson", "department": "Customer Success", "start_date": "2026-02-28",
        "event": "offboarding",
        "okta": "Done", "google_workspace": "Done", "slack": "Done",
        "jira": "Done", "zoom": "Done", "laptop_issued": "Recovered",
        "status": "Complete", "notes": "All access revoked, device returned"
    },
    {
        "name": "Frank Davis", "department": "Product", "start_date": "2026-03-14",
        "event": "offboarding",
        "okta": "Done", "google_workspace": "Done", "slack": "Pending",
        "jira": "Pending", "zoom": "Pending", "laptop_issued": "Pending",
        "status": "In Progress", "notes": "Slack/Jira/Zoom deprovisioning pending"
    },
]

onboarding_df = pd.DataFrame(onboarding_records)

# --- License audit data ---
license_records = [
    {"tool": "Okta", "total_seats": 200, "active_users": 187, "inactive_30d": 8, "unassigned": 5, "monthly_cost_gbp": 1200},
    {"tool": "Google Workspace", "total_seats": 200, "active_users": 190, "inactive_30d": 5, "unassigned": 5, "monthly_cost_gbp": 1400},
    {"tool": "Slack", "total_seats": 180, "active_users": 175, "inactive_30d": 3, "unassigned": 2, "monthly_cost_gbp": 900},
    {"tool": "Jira", "total_seats": 120, "active_users": 98, "inactive_30d": 12, "unassigned": 10, "monthly_cost_gbp": 600},
    {"tool": "Zoom", "total_seats": 150, "active_users": 130, "inactive_30d": 10, "unassigned": 10, "monthly_cost_gbp": 750},
]

license_df = pd.DataFrame(license_records)

# Summary metrics
license_summary = {
    "total_monthly_cost_gbp": sum(r["monthly_cost_gbp"] for r in license_records),
    "total_inactive_seats": sum(r["inactive_30d"] for r in license_records),
    "potential_savings_gbp": round(
        sum(r["monthly_cost_gbp"] * (r["inactive_30d"] / r["total_seats"]) for r in license_records), 2
    ),
}

# --- Support ticket summary ---
support_summary = {
    "open_tickets": 14,
    "avg_resolution_hours": 3.8,
    "sla_compliance_pct": 94,
    "onboarding_tasks_pending": 6,
    "table": pd.DataFrame([
        {"category": "Access / IAM", "open": 5, "closed_this_week": 12, "avg_hours": 2.1},
        {"category": "SaaS Tool Issues", "open": 4, "closed_this_week": 9, "avg_hours": 3.5},
        {"category": "Onboarding Support", "open": 3, "closed_this_week": 7, "avg_hours": 4.2},
        {"category": "Hardware / Laptop", "open": 2, "closed_this_week": 4, "avg_hours": 6.0},
    ])
}

# --- IT Knowledge Base entries ---
knowledge_base = [
    {
        "id": "KB001",
        "title": "Okta: Reset user password and unlock account",
        "tags": ["okta", "password", "access", "iam"],
        "procedure": (
            "1. Log in to Okta Admin Console.\n"
            "2. Navigate to Directory > People and search for the user.\n"
            "3. Click the user and select 'Reset Password'.\n"
            "4. If account is locked, click 'Unlock' before resetting.\n"
            "5. Choose 'Send reset email' or 'Set password manually'.\n"
            "6. Confirm with the user and update the support ticket."
        )
    },
    {
        "id": "KB002",
        "title": "Google Workspace: Provision a new user account",
        "tags": ["google workspace", "provisioning", "onboarding", "iam"],
        "procedure": (
            "1. Log in to Google Admin Console (admin.google.com).\n"
            "2. Go to Directory > Users > Add new user.\n"
            "3. Fill in first name, last name, and primary email.\n"
            "4. Assign to the correct organisational unit (OU).\n"
            "5. Set temporary password and require change on first login.\n"
            "6. Assign Google Workspace licence from the Licences tab.\n"
            "7. Add user to relevant Google Groups.\n"
            "8. Update the onboarding tracker."
        )
    },
    {
        "id": "KB003",
        "title": "Slack: Deactivate a departing user account",
        "tags": ["slack", "offboarding", "deprovisioning"],
        "procedure": (
            "1. Log in to Slack Admin (your-workspace.slack.com/admin).\n"
            "2. Navigate to Members and search for the user.\n"
            "3. Click the user and select 'Deactivate account'.\n"
            "4. Confirm deactivation — this revokes access immediately.\n"
            "5. Export the user's message history if required by policy.\n"
            "6. Update the offboarding checklist."
        )
    },
    {
        "id": "KB004",
        "title": "Jira: Grant project access and assign licence",
        "tags": ["jira", "access", "provisioning", "iam"],
        "procedure": (
            "1. Log in to Jira Administration.\n"
            "2. Go to User Management > Users and find or create the user.\n"
            "3. Assign the appropriate product access (Jira Software, Service Desk).\n"
            "4. Add user to the relevant Jira project roles.\n"
            "5. Notify the user of their access.\n"
            "6. Update the provisioning tracker."
        )
    },
    {
        "id": "KB005",
        "title": "Zoom: Remove a departing user's licence",
        "tags": ["zoom", "offboarding", "licence", "deprovisioning"],
        "procedure": (
            "1. Log in to Zoom Admin Portal (zoom.us/account).\n"
            "2. Go to User Management > Users.\n"
            "3. Search for the departing user.\n"
            "4. Select 'Deactivate' or 'Delete' based on policy.\n"
            "5. Reassign or release the licence.\n"
            "6. Update offboarding checklist and licence audit tracker."
        )
    },
]
