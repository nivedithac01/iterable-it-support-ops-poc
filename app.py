"""
app.py — Streamlit dashboard for Iterable IT Support Ops POC.

Demonstrates SaaS provisioning tracking, licence audit, onboarding visibility,
and IT knowledge base search — key capabilities for an IT Support Analyst role.

Run:
  streamlit run app.py
"""

import streamlit as st
from sample_data import (
    license_df,
    license_summary,
    onboarding_df,
    support_summary,
)
from it_ops import search_knowledge_base

st.set_page_config(
    page_title="Iterable IT Support Ops POC",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Iterable IT Support Ops")
st.caption(
    "SaaS provisioning tracker, licence audit, onboarding visibility, and IT knowledge base — "
    "demonstrating key Associate IT Support Analyst capabilities"
)

# --- Top-level metrics ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Open Tickets", support_summary["open_tickets"])
col2.metric("SLA Compliance", f"{support_summary['sla_compliance_pct']}%")
col3.metric("Onboarding Tasks Pending", support_summary["onboarding_tasks_pending"])
col4.metric("Inactive SaaS Seats (30d)", license_summary["total_inactive_seats"])

st.divider()

# --- Tabs ---
tab1, tab2, tab3, tab4 = st.tabs([
    "Onboarding & Offboarding",
    "Licence Audit",
    "Support Tickets",
    "Knowledge Base",
])

with tab1:
    st.subheader("User Provisioning Tracker")
    st.caption("Track Okta, Google Workspace, Slack, Jira, and Zoom provisioning for all active events")

    event_filter = st.radio("Event type", ["All", "onboarding", "offboarding"], horizontal=True)
    filtered = onboarding_df if event_filter == "All" else onboarding_df[onboarding_df["event"] == event_filter]

    status_filter = st.multiselect(
        "Filter by status",
        options=["Complete", "In Progress", "Pending"],
        default=["Complete", "In Progress", "Pending"],
    )
    filtered = filtered[filtered["status"].isin(status_filter)]

    display_cols = ["name", "department", "event", "start_date", "okta",
                    "google_workspace", "slack", "jira", "zoom", "laptop_issued", "status", "notes"]
    st.dataframe(filtered[display_cols], use_container_width=True)

    st.subheader("Offboarding Checklist Generator")
    st.caption("Select a user to generate their deprovisioning checklist")
    offboard_users = onboarding_df[onboarding_df["event"] == "offboarding"]["name"].tolist()
    selected_user = st.selectbox("Select user", options=offboard_users)
    if selected_user:
        row = onboarding_df[onboarding_df["name"] == selected_user].iloc[0]
        tools = ["okta", "google_workspace", "slack", "jira", "zoom", "laptop_issued"]
        checklist_items = []
        for tool in tools:
            label = tool.replace("_", " ").title()
            done = row[tool] in ("Done", "Recovered")
            checklist_items.append({"Step": label, "Status": row[tool], "Complete": "Yes" if done else "No"})
        import pandas as pd
        checklist_df = pd.DataFrame(checklist_items)
        st.dataframe(checklist_df, use_container_width=True)
        overall = row["status"]
        color = "green" if overall == "Complete" else "orange"
        st.markdown(f"**Overall status:** :{color}[{overall}]")

with tab2:
    st.subheader("SaaS Licence Audit")
    st.caption("Monitor seat usage, inactive accounts, and potential licence savings")

    col_a, col_b = st.columns(2)
    col_a.metric(
        "Total Monthly Cost",
        f"£{license_summary['total_monthly_cost_gbp']:,}",
    )
    col_b.metric(
        "Potential Monthly Savings",
        f"£{license_summary['potential_savings_gbp']:.2f}",
        delta=f"-{license_summary['total_inactive_seats']} inactive seats",
        delta_color="inverse",
    )

    st.dataframe(license_df, use_container_width=True)

    st.subheader("Utilisation by Tool")
    import pandas as pd
    util_df = license_df[["tool", "active_users", "inactive_30d", "unassigned"]].set_index("tool")
    st.bar_chart(util_df)

with tab3:
    st.subheader("Ticket Summary")
    st.caption("Current open ticket volumes by category")

    col_x, col_y = st.columns(2)
    col_x.metric("Open Tickets", support_summary["open_tickets"])
    col_y.metric("Avg Resolution (hrs)", support_summary["avg_resolution_hours"])

    st.dataframe(support_summary["table"], use_container_width=True)

with tab4:
    st.subheader("IT Knowledge Base")
    st.caption("Search IT procedures for Okta, Google Workspace, Slack, Jira, Zoom, and more")

    query = st.text_input("Search procedures", placeholder="e.g. okta password reset, slack offboarding")
    if query:
        results = search_knowledge_base(query)
        if not results:
            st.info(f"No articles found matching '{query}'")
        else:
            st.success(f"Found {len(results)} article(s)")
            for article in results:
                with st.expander(f"[{article['id']}] {article['title']}"):
                    st.markdown(f"**Tags:** {', '.join(article['tags'])}")
                    st.code(article["procedure"], language=None)
    else:
        st.info("Enter a search term above to find relevant IT procedures.")
