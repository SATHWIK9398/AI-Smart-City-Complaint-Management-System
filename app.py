import streamlit as st
from pages.complaint import complaint_page
from database.db import create_table

create_table()

st.set_page_config(
    page_title="AI Smart City",
    page_icon="🏙️",
    layout="wide"
)

st.title("🏙️ AI Smart City Complaint Management System")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📝 Submit Complaint"
    ]
)

if menu == "🏠 Home":

    st.header("Welcome 👋")

    st.write("""
Report city problems quickly and easily.

Examples:

- Road Damage
- Street Light
- Garbage
- Water Leakage
- Drainage Problem
- Overgrown Trees
""")

elif menu == "📝 Submit Complaint":

    complaint_page()