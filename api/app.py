import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="FinOps Copilot", layout="wide")
st.title("💸 FinOps Copilot")
st.markdown("Ask questions or explore KPIs below.")

# ===================== CHAT BOX =====================
st.subheader("🧠 Ask a FinOps Question")

query = st.text_input("Enter your question", placeholder="e.g. Why did spend spike in May?")
if st.button("Ask"):
    if query:
        response = requests.post(f"{API_URL}/ask", json={"query": query})
        result = response.json()
        st.markdown(f"**Answer:** {result['answer']}")
    else:
        st.warning("Please enter a question.")

# ===================== KPI DASHBOARD =====================
st.subheader("📊 KPI Dashboard")

month = st.text_input("Invoice month (YYYY-MM)", value="2025-08")
if st.button("Get Monthly Cost"):
    res = requests.get(f"{API_URL}/kpi/monthly-cost", params={"month": month})
    data = res.json()
    st.write(data["cost_by_service"])

if st.button("Get Top Cost Drivers"):
    res = requests.get(f"{API_URL}/kpi/top-drivers", params={"month": month, "n": 5})
    data = res.json()
    st.write(data["top_drivers"])

if st.button("Show 6-Month Trend"):
    res = requests.get(f"{API_URL}/kpi/trend")
    data = res.json()
    st.line_chart({d["month"]: d["total_cost"] for d in data["trend"]})

# ===================== RECOMMENDATIONS =====================
st.subheader("💡 Recommendations")

if st.button("Detect Idle Resources"):
    res = requests.get(f"{API_URL}/recommend/idle")
    st.write(res.json())

if st.button("Detect Missing Owner Tags"):
    res = requests.get(f"{API_URL}/recommend/missing-tags")
    st.write(res.json())
