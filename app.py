import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Smart City",
    page_icon="🏙️",
    layout="wide"
)

# Header
st.title("🏙️ AI Smart City Complaint Management System")

st.write(
    "Welcome! This application helps citizens report city problems using AI."
)

st.divider()

# Two Columns
col1, col2 = st.columns(2)

with col1:
    st.subheader("👨 Citizen Portal")

    st.write("Citizens can report issues such as:")

    st.markdown("""
    - 🛣️ Road Damage
    - 💡 Street Light Problem
    - 🗑️ Garbage Issue
    - 💧 Water Leakage
    - 🌧️ Water Logging
    """)

    if st.button("Report Complaint"):
        st.success("Complaint page will be added in Part 2.")

with col2:
    st.subheader("🛠️ Admin Portal")

    st.write("Municipal officers can:")

    st.markdown("""
    - View Complaints
    - Assign Departments
    - Track Progress
    - Resolve Issues
    """)

    if st.button("Open Dashboard"):
        st.success("Admin Dashboard will be added in Part 2.")

st.divider()

st.subheader("📌 About Project")

st.info("""
AI Smart City Complaint Management System allows citizens to report city problems.
In future parts, we will add:

✅ AI Complaint Classification

✅ Image Upload

✅ Voice Complaint

✅ Maps

✅ Complaint Tracking

✅ Admin Dashboard

✅ Gemini AI Integration
""")

st.success("🎉 Part 1 Completed Successfully!")