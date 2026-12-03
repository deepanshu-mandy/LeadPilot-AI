
import streamlit as st
import pandas as pd

from scoring import calculate_lead_score
from ai_engine import generate_outreach, get_generation_metrics
from database import (
    initialize_database,
    save_lead,
    get_all_leads,
    update_lead_status,
    delete_lead
)

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="LeadPilot AI | Sales Intelligence",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

initialize_database()

# =====================================================
# PROFESSIONAL UI THEME
# =====================================================

st.markdown("""
<style>

:root {
    --navy: #142B45;
    --navy-light: #1E3A5A;
    --teal: #087F6B;
    --teal-hover: #066656;
    --bg: #F3F6FA;
    --white: #FFFFFF;
    --text: #172B40;
    --muted: #64748B;
    --border: #DCE4ED;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text) !important;
}

[data-testid="stHeader"] {
    background: var(--bg) !important;
    border-bottom: 1px solid var(--border);
    z-index: 999;
}

[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    pointer-events: auto !important;
    position: fixed !important;
    top: 12px;
    left: 12px;
    z-index: 10000 !important;
    background: var(--navy) !important;
    border: 1px solid var(--navy-light) !important;
    border-radius: 9px !important;
    box-shadow: 0 3px 10px rgba(20,43,69,0.20);
}

[data-testid="collapsedControl"] button {
    background: var(--navy) !important;
    color: white !important;
    border-radius: 9px !important;
}

[data-testid="collapsedControl"] svg {
    color: white !important;
    fill: white !important;
    stroke: white !important;
}

[data-testid="stSidebar"] {
    background: var(--navy) !important;
    border-right: 1px solid var(--navy-light);
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] p {
    color: #CBD5E1 !important;
}

[data-testid="stSidebar"] button {
    visibility: visible !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: transparent;
    border-radius: 8px;
    padding: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: var(--navy-light);
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

html, body, [class*="css"] {
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

h1, h2, h3 {
    color: var(--text) !important;
    font-weight: 750 !important;
}

h1 {
    letter-spacing: -1px;
}

p, label, li {
    color: #475569;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 20px;
    box-shadow: 0 3px 12px rgba(16,24,40,0.04);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 14px !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"] {
    color: var(--navy) !important;
    font-size: 30px !important;
    font-weight: 800 !important;
}

.custom-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    box-shadow: 0 3px 12px rgba(16,24,40,0.04);
    margin-bottom: 15px;
}

.metric-label {
    font-size: 14px;
    font-weight: 700;
    color: var(--muted);
}

.metric-number {
    font-size: 32px;
    font-weight: 800;
    color: var(--navy);
    margin-top: 8px;
}

.metric-caption {
    font-size: 12px;
    color: var(--muted);
    margin-top: 5px;
}

.stButton button,
.stDownloadButton button,
[data-testid="stFormSubmitButton"] button {
    background: var(--teal) !important;
    color: white !important;
    border: 1px solid var(--teal) !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 42px;
}

.stButton button:hover,
.stDownloadButton button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: var(--teal-hover) !important;
    border-color: var(--teal-hover) !important;
    color: white !important;
}

.stButton button svg,
.stDownloadButton button svg,
[data-testid="stFormSubmitButton"] button svg {
    color: white !important;
    fill: white !important;
    stroke: white !important;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: white !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
    border-radius: 9px !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: white !important;
    border-radius: 9px;
}

[data-testid="stForm"] {
    background: white;
    border: 1px solid var(--border);
    padding: 24px;
    border-radius: 15px;
}

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

hr {
    border-color: var(--border);
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stProgressBar"] > div > div {
    background: var(--teal) !important;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("# 🚀 LeadPilot AI")
    st.caption("INTELLIGENT SALES PROSPECTING")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigate",
        [
            "Dashboard",
            "Prospect Intelligence",
            "Lead Manager"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### ⚙️ ICP Configuration")

    st.caption("Define your Ideal Customer Profile.")

    target_roles = st.text_area(
        "Target Job Titles",
        "Head of Sales, Sales Director, VP Sales, Business Development",
        height=90
    )

    target_industries = st.text_area(
        "Target Industries",
        "SaaS, IT Services, FinTech, Software",
        height=75
    )

    min_size = st.number_input(
        "Minimum Company Size",
        min_value=1,
        value=50
    )

    max_size = st.number_input(
        "Maximum Company Size",
        min_value=1,
        value=1000
    )

    st.divider()

    st.caption("Powered by Gemini AI")
    st.caption("LeadPilot AI • Sales Intelligence Platform")


# =====================================================
# DATA AND METRICS
# =====================================================

leads = get_all_leads()

if not leads.empty:

    total_leads = len(leads)
    high_leads = int((leads["Priority"] == "High").sum())
    avg_score = round(leads["Score"].mean(), 1)
    contacted = int((leads["Status"] == "Contacted").sum())
    converted = int((leads["Status"] == "Converted").sum())

else:

    total_leads = 0
    high_leads = 0
    avg_score = 0
    contacted = 0
    converted = 0


# =====================================================
# REUSABLE PAGE HEADER
# =====================================================

def page_header(title, subtitle):

    st.markdown(
        f"""
        <div style="margin-bottom:25px;">
            <h1 style="
                font-size:34px;
                font-weight:800;
                color:#172B40;
                margin-bottom:5px;">
                {title}
            </h1>
            <p style="
                color:#64748B;
                font-size:15px;
                font-weight:500;
                margin-top:0;">
                {subtitle}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    page_header(
        "Sales Intelligence Dashboard",
        "Monitor prospect qualification, lead performance and outreach activity."
    )

    st.markdown("### Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Total Prospects", total_leads)

    with c2:
        st.metric("High Priority Leads", high_leads)

    with c3:
        st.metric("Average Lead Score", avg_score)

    with c4:
        st.metric("Contacted Leads", contacted)

    # -----------------------------------------------
    # AI GENERATION PERFORMANCE
    # -----------------------------------------------

    st.markdown("---")
    st.markdown("### 🤖 AI Generation Performance")

    ai_metrics = get_generation_metrics()

    ai1, ai2, ai3, ai4 = st.columns(4)

    with ai1:
        st.metric(
            "Generation Attempts",
            ai_metrics["attempts"]
        )

    with ai2:
        st.metric(
            "Successful Generations",
            ai_metrics["successes"]
        )

    with ai3:
        st.metric(
            "Failed Generations",
            ai_metrics["failures"]
        )

    with ai4:
        st.metric(
            "Success Rate",
            f'{ai_metrics["success_rate"]}%'
        )

    time1, time2 = st.columns(2)

    with time1:
        st.metric(
            "Average Generation Time",
            f'{ai_metrics["average_time"]} sec'
        )

    with time2:
        st.metric(
            "Total Generation Time",
            f'{ai_metrics["total_time"]} sec'
        )

    st.caption(
        "AI performance metrics are tracked in the current application "
        "process and reset when the app process restarts."
    )

    st.markdown("---")

    if leads.empty:

        st.markdown(
            """
            <div class="custom-card" style="text-align:center;padding:55px;">
                <div style="font-size:42px;">🎯</div>
                <h2 style="color:#172B40;">Your sales pipeline starts here</h2>
                <p style="color:#64748B;">
                    No prospects have been added yet.
                    Start by analyzing your first prospect.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("＋ Analyze Your First Prospect", type="primary"):
            st.info("Select Prospect Intelligence from the sidebar.")

    else:

        left, right = st.columns([1.15, 1])

        with left:

            st.markdown("### Lead Priority Distribution")

            priority_data = (
                leads["Priority"]
                .value_counts()
                .reindex(["High", "Medium", "Low"], fill_value=0)
            )

            priority_df = pd.DataFrame({
                "Number of Leads": priority_data
            })

            st.bar_chart(
                priority_df,
                color="#087F6B",
                height=280
            )

        with right:

            st.markdown("### Outreach Pipeline")

            status_order = [
                "New", "Qualified", "Contacted", "Replied", "Converted"
            ]

            status_data = (
                leads["Status"]
                .value_counts()
                .reindex(status_order, fill_value=0)
            )

            status_df = pd.DataFrame({
                "Number of Leads": status_data
            })

            st.bar_chart(
                status_df,
                color="#D97736",
                height=280
            )

        st.markdown("---")
        st.markdown("### Lead Pipeline")

        pipeline_cols = st.columns(5)

        for col, status in zip(pipeline_cols, status_order):

            count = int((leads["Status"] == status).sum())

            with col:
                st.markdown(
                    f"""
                    <div class="custom-card">
                        <div class="metric-label">{status}</div>
                        <div class="metric-number">{count}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        st.markdown("### Recent Prospects")

        display_columns = [
            "ID", "Name", "Company", "Role",
            "Score", "Priority", "Status"
        ]

        st.dataframe(
            leads[display_columns].head(10),
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# PROSPECT INTELLIGENCE
# =====================================================

elif page == "Prospect Intelligence":

    page_header(
        "Prospect Intelligence",
        "Analyze prospects, qualify leads and generate personalized sales outreach."
    )

    with st.form("prospect_form"):

        st.markdown("### 👤 Prospect Information")

        st.caption(
            "Enter prospect and company details to begin qualification."
        )

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Prospect Name *",
                placeholder="Example: Rahul Sharma"
            )

            company = st.text_input(
                "Company Name *",
                placeholder="Example: TechNova"
            )

            role = st.text_input(
                "Job Designation *",
                placeholder="Example: Head of Sales"
            )

            industry = st.text_input(
                "Industry *",
                placeholder="Example: SaaS"
            )

        with col2:

            company_size = st.number_input(
                "Number of Employees",
                min_value=1,
                value=100
            )

            product = st.text_input(
                "Product / Service Being Offered *",
                placeholder="Example: AI-powered sales automation"
            )

            objective = st.selectbox(
                "Outreach Objective",
                [
                    "Book a meeting",
                    "Introduce a product",
                    "Explore partnership",
                    "Generate leads"
                ]
            )

            tone = st.selectbox(
                "Communication Tone",
                [
                    "Professional",
                    "Friendly",
                    "Persuasive",
                    "Conversational"
                ]
            )

        st.markdown("### 🔎 Prospect Research")

        context = st.text_area(
            "Prospect Research / Company Context",
            placeholder=(
                "Add publicly available company information, "
                "business requirements or relevant prospect details..."
            ),
            height=130
        )

        col3, col4 = st.columns(2)

        with col3:
            length = st.selectbox(
                "Message Length",
                ["Short", "Medium", "Detailed"]
            )

        with col4:
            sender_name = st.text_input(
                "Your Name (Sender)",
                placeholder="Example: Your Name"
            )

        st.markdown("---")

        submitted = st.form_submit_button(
            "✨ Analyze Prospect & Generate Outreach",
            type="primary",
            use_container_width=True
        )

    if submitted:

        for key in [
            "result", "score", "priority", "breakdown", "saved"
        ]:
            st.session_state.pop(key, None)

        if not all([
            name.strip(),
            company.strip(),
            role.strip(),
            industry.strip(),
            product.strip()
        ]):

            st.error("Please fill in all required fields marked with *.")

        elif min_size > max_size:

            st.error(
                "Minimum company size cannot exceed maximum company size."
            )

        else:

            roles_list = [
                x.strip() for x in target_roles.split(",") if x.strip()
            ]

            industries_list = [
                x.strip() for x in target_industries.split(",") if x.strip()
            ]

            score, priority, breakdown = calculate_lead_score(
                role,
                industry,
                int(company_size),
                context,
                product,
                roles_list,
                industries_list,
                min_size,
                max_size
            )

            try:

                with st.spinner(
                    "Gemini AI is analyzing the prospect and preparing personalized outreach..."
                ):

                    result = generate_outreach(
                        name,
                        company,
                        role,
                        industry,
                        int(company_size),
                        context,
                        product,
                        objective,
                        tone,
                        length,
                        score,
                        priority,
                        sender_name=sender_name
                    )

                save_lead(
                    name,
                    company,
                    role,
                    industry,
                    int(company_size),
                    score,
                    priority,
                    result
                )

                st.session_state["result"] = result
                st.session_state["score"] = score
                st.session_state["priority"] = priority
                st.session_state["breakdown"] = breakdown
                st.session_state["saved"] = True

                st.success("Prospect analyzed and saved successfully!")

                # Show current AI generation metrics
                current_metrics = get_generation_metrics()

                st.info(
                    f"AI generation completed in "
                    f"{current_metrics['total_time']:.2f} seconds total "
                    f"across {current_metrics['attempts']} attempts."
                )

            except Exception as error:

                st.error(f"AI generation failed: {error}")

    if "result" in st.session_state:

        st.markdown("---")
        st.markdown("### 📊 Lead Qualification Results")

        score = st.session_state["score"]
        priority = st.session_state["priority"]
        breakdown = st.session_state["breakdown"]

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Lead Score", f"{score}/100")
            st.progress(score / 100)

        with col2:
            st.metric("Lead Priority", priority)

        st.markdown("### Scoring Breakdown")

        score_df = pd.DataFrame({
            "Criteria": list(breakdown.keys()),
            "Points": list(breakdown.values())
        })

        st.dataframe(
            score_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "The qualification score is based on configured ICP matching rules. "
            "It is a heuristic, not a prediction of conversion."
        )

        st.markdown("---")
        st.markdown("### ✨ AI-Generated Sales Intelligence")

        st.markdown(st.session_state["result"])

        st.download_button(
            "📥 Download Outreach Report",
            data=st.session_state["result"],
            file_name="leadpilot_outreach.txt",
            mime="text/plain"
        )


# =====================================================
# LEAD MANAGER
# =====================================================

elif page == "Lead Manager":

    page_header(
        "Lead Manager",
        "Manage prospects, track outreach progress and export campaign data."
    )

    leads = get_all_leads()

    if leads.empty:

        st.info(
            "No prospects available yet. Generate your first prospect analysis."
        )

    else:

        st.markdown("### Saved Prospects")

        st.metric("Total Saved Leads", len(leads))

        display_columns = [
            "ID", "Name", "Company", "Role",
            "Industry", "Score", "Priority", "Status"
        ]

        st.dataframe(
            leads[display_columns],
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")
        st.markdown("### Update Lead Status")

        col1, col2 = st.columns(2)

        with col1:
            selected_id = st.selectbox(
                "Select Prospect ID",
                leads["ID"].tolist()
            )

        with col2:
            selected_status = st.selectbox(
                "New Status",
                ["New", "Qualified", "Contacted", "Replied", "Converted"]
            )

        if st.button("Update Status", type="primary"):

            update_lead_status(selected_id, selected_status)
            st.success("Lead status updated successfully.")
            st.rerun()

        st.markdown("---")
        st.markdown("### Generated Outreach")

        selected_outreach_id = st.selectbox(
            "Select Lead to View Outreach",
            leads["ID"].tolist(),
            key="outreach_id"
        )

        selected_lead = leads[
            leads["ID"] == selected_outreach_id
        ].iloc[0]

        st.markdown(
            f"**{selected_lead['Name']} — {selected_lead['Company']}**"
        )

        st.markdown(selected_lead["Outreach"])

        st.markdown("---")
        st.markdown("### Export Campaign Data")

        export_data = leads.drop(
            columns=["Outreach"],
            errors="ignore"
        )

        csv = export_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Leads CSV",
            data=csv,
            file_name="leadpilot_campaign.csv",
            mime="text/csv"
        )

        st.markdown("---")
        st.markdown("### Delete a Prospect")

        delete_id = st.selectbox(
            "Select Prospect ID to Delete",
            leads["ID"].tolist(),
            key="delete_id"
        )

        if st.button("Delete Selected Lead", type="secondary"):

            delete_lead(delete_id)
            st.success("Prospect deleted successfully.")
            st.rerun()
