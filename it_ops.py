"""
it_ops.py — Core IT operations logic for the Iterable IT Support Ops POC.

Provides:
- Knowledge base search (CLI and importable)
- Offboarding checklist generator
- License audit summary
- Onboarding status checker

Usage (CLI):
  python it_ops.py --search "okta password reset"
  python it_ops.py --search "slack deprovisioning"
  python it_ops.py --checklist offboard --user "Emma Wilson"
  python it_ops.py --audit
  python it_ops.py --status --user "Alice Brown"
"""

from __future__ import annotations

import argparse
import sys
from typing import Optional

from sample_data import knowledge_base, license_df, license_summary, onboarding_df, support_summary


# ---------------------------------------------------------------------------
# Knowledge Base
# ---------------------------------------------------------------------------

def search_knowledge_base(query: str) -> list[dict]:
    """Return KB articles matching any keyword in the query."""
    terms = query.lower().split()
    results = []
    for article in knowledge_base:
        searchable = (article["title"] + " " + " ".join(article["tags"])).lower()
        if any(term in searchable for term in terms):
            results.append(article)
    return results


def print_kb_article(article: dict) -> None:
    print(f"\n[{article['id']}] {article['title']}")
    print(f"Tags: {', '.join(article['tags'])}")
    print("-" * 60)
    print(article["procedure"])


# ---------------------------------------------------------------------------
# Offboarding Checklist
# ---------------------------------------------------------------------------

OFFBOARDING_STEPS = [
    ("Suspend Okta account", "okta"),
    ("Remove from Google Workspace groups and suspend account", "google_workspace"),
    ("Deactivate Slack account", "slack"),
    ("Revoke Jira access and release licence", "jira"),
    ("Remove Zoom licence and deactivate user", "zoom"),
    ("Recover company laptop/device", "laptop_issued"),
    ("Update IT asset register", None),
    ("Notify People Operations that offboarding is complete", None),
]


def generate_offboarding_checklist(user_name: str) -> None:
    """Print a per-user offboarding checklist with current status."""
    matches = onboarding_df[
        (onboarding_df["name"].str.lower() == user_name.lower()) &
        (onboarding_df["event"] == "offboarding")
    ]

    print(f"\nOffboarding checklist for: {user_name}")
    print("=" * 60)

    if matches.empty:
        print(f"  No offboarding record found for '{user_name}'.")
        print("  Generating blank checklist:\n")
        for step, _ in OFFBOARDING_STEPS:
            print(f"  [ ] {step}")
        return

    row = matches.iloc[0]
    for step, field in OFFBOARDING_STEPS:
        if field and field in row.index:
            status = row[field]
            tick = "x" if status == "Done" or status == "Recovered" else " "
        else:
            tick = " "
        print(f"  [{tick}] {step}")

    print(f"\nOverall status: {row['status']}")
    if row["notes"]:
        print(f"Notes: {row['notes']}")


# ---------------------------------------------------------------------------
# License Audit
# ---------------------------------------------------------------------------

def print_license_audit() -> None:
    """Print a summary of SaaS licence usage and optimization opportunities."""
    print("\nSaaS Licence Audit")
    print("=" * 60)
    print(f"{'Tool':<20} {'Seats':<8} {'Active':<8} {'Inactive(30d)':<15} {'Monthly GBP'}")
    print("-" * 60)
    for _, row in license_df.iterrows():
        print(
            f"{row['tool']:<20} {row['total_seats']:<8} {row['active_users']:<8} "
            f"{row['inactive_30d']:<15} £{row['monthly_cost_gbp']}"
        )
    print("-" * 60)
    print(f"\nTotal monthly SaaS cost: £{license_summary['total_monthly_cost_gbp']}")
    print(f"Total inactive seats (30d): {license_summary['total_inactive_seats']}")
    print(f"Estimated monthly savings from cleanup: £{license_summary['potential_savings_gbp']:.2f}")


# ---------------------------------------------------------------------------
# Onboarding Status
# ---------------------------------------------------------------------------

def print_user_status(user_name: str) -> None:
    """Print the provisioning status for a given user."""
    matches = onboarding_df[onboarding_df["name"].str.lower() == user_name.lower()]

    if matches.empty:
        print(f"\nNo onboarding/offboarding record found for '{user_name}'.")
        return

    row = matches.iloc[0]
    print(f"\nUser: {row['name']} ({row['department']}) — {row['event'].upper()}")
    print(f"Date: {row['start_date']} | Status: {row['status']}")
    print("-" * 40)
    tools = ["okta", "google_workspace", "slack", "jira", "zoom", "laptop_issued"]
    for tool in tools:
        label = tool.replace("_", " ").title()
        print(f"  {label:<25} {row[tool]}")
    if row["notes"]:
        print(f"\nNotes: {row['notes']}")


# ---------------------------------------------------------------------------
# Support Summary
# ---------------------------------------------------------------------------

def print_support_summary() -> None:
    """Print current open ticket summary."""
    print("\nIT Support Summary")
    print("=" * 60)
    print(f"Open tickets:              {support_summary['open_tickets']}")
    print(f"Avg resolution (hours):    {support_summary['avg_resolution_hours']}")
    print(f"SLA compliance:            {support_summary['sla_compliance_pct']}%")
    print(f"Onboarding tasks pending:  {support_summary['onboarding_tasks_pending']}")
    print("\nTicket breakdown:")
    print(support_summary["table"].to_string(index=False))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Iterable IT Support Ops — knowledge base, checklists, and licence audit"
    )
    parser.add_argument("--search", metavar="QUERY", help="Search the IT knowledge base")
    parser.add_argument("--checklist", choices=["offboard"], help="Generate a checklist type")
    parser.add_argument("--user", metavar="NAME", help="User name for checklist or status")
    parser.add_argument("--audit", action="store_true", help="Print SaaS licence audit")
    parser.add_argument("--status", action="store_true", help="Print provisioning status for --user")
    parser.add_argument("--summary", action="store_true", help="Print open ticket summary")
    args = parser.parse_args()

    if args.search:
        results = search_knowledge_base(args.search)
        if not results:
            print(f"No KB articles found matching: '{args.search}'")
        else:
            print(f"Found {len(results)} article(s) matching '{args.search}':")
            for article in results:
                print_kb_article(article)
        return 0

    if args.checklist == "offboard":
        if not args.user:
            print("ERROR: --user NAME is required with --checklist offboard")
            return 1
        generate_offboarding_checklist(args.user)
        return 0

    if args.audit:
        print_license_audit()
        return 0

    if args.status:
        if not args.user:
            print("ERROR: --user NAME is required with --status")
            return 1
        print_user_status(args.user)
        return 0

    if args.summary:
        print_support_summary()
        return 0

    # Default: show summary
    print_support_summary()
    print_license_audit()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
