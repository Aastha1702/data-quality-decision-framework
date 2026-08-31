import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Data Quality Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# Load Data
# -------------------------------
quality = pd.read_csv("../data/processed/quality_summary.csv")
impact = pd.read_csv("../data/processed/impact_scores.csv")
priority = pd.read_csv("../data/processed/final_priority_scores.csv")

# -------------------------------
# Title
# -------------------------------
st.title("📊 Decision Analytics Framework Dashboard")

st.markdown("""
### Prioritizing Data Quality Interventions using Business Impact Assessment and AHP

**MBA Business Analytics – BITS Pilani WILP**

Developed by **Aastha Gupta**
""")

st.divider()

# -------------------------------
# KPI Cards
# -------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Issues",
    len(priority)
)

col2.metric(
    "Highest Priority",
    priority.iloc[0]["Issue_Type"]
)

col3.metric(
    "Highest AHP Score",
    priority.iloc[0]["AHP_Priority_Score"]
)

col4.metric(
    "Framework",
    "AHP"
)

st.divider()

# -------------------------------
# Quality Summary
# -------------------------------

st.header("Detected Data Quality Issues")

st.dataframe(
    quality,
    use_container_width=True
)

# -------------------------------
# Bar Chart
# -------------------------------

fig1 = px.bar(
    quality,
    x="Issue_Type",
    y="Detected_Count",
    title="Detected Data Quality Issues",
    text="Detected_Count"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

st.divider()

# -------------------------------
# Business Impact
# -------------------------------

st.header("Business Impact Assessment")

st.dataframe(
    impact,
    use_container_width=True
)

fig2 = px.bar(
    impact,
    x="Issue_Type",
    y="Impact_Score",
    color="Impact_Score",
    title="Business Impact Score"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

st.divider()

# -------------------------------
# AHP Ranking
# -------------------------------

st.header("Final AHP Priority Ranking")

st.dataframe(
    priority,
    use_container_width=True
)

fig3 = px.bar(
    priority,
    x="Issue_Type",
    y="AHP_Priority_Score",
    color="AHP_Priority_Score",
    text="AHP_Priority_Score",
    title="AHP Priority Ranking"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# -------------------------------
# Findings
# -------------------------------

st.header("Key Findings")

st.success("""
• Volume Anomaly received the highest priority score.

• Schema Drift ranked second due to its high severity.

• Broken Relationships significantly affect data integrity.

• Missing Values require moderate attention.

• Duplicate Records and Late Arriving Data received comparatively lower priority scores.
""")

st.divider()

# -------------------------------
# Conclusion
# -------------------------------

st.header("Conclusion")

st.info("""
The proposed framework successfully integrates data quality detection,
business impact assessment, and the Analytic Hierarchy Process (AHP)
to prioritize data quality issues.

The dashboard enables decision-makers to identify critical issues,
understand their impact, and allocate resources effectively.
""")

st.divider()

st.caption("Developed by Aastha Gupta | MBA Business Analytics | BITS Pilani WILP")