import streamlit as st
from database.db import (
    get_all_complaints,
    get_statistics,
    update_status
)

st.title("🛠️ Admin Dashboard")
total, pending, in_progress, resolved = get_statistics()

st.subheader("📊 Dashboard Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total", total)
col2.metric("Pending", pending)
col3.metric("In Progress", in_progress)
col4.metric("Resolved", resolved)

st.divider()

st.subheader("📋 All Complaints")

complaints = get_all_complaints()

if len(complaints) == 0:
    st.info("No complaints found.")

else:

    for complaint in complaints:

        with st.expander(
            f"Complaint #{complaint[0]} - {complaint[1]}"
        ):

            st.write(f"**Description:** {complaint[2]}")
            st.write(f"**Category:** {complaint[3]}")
            st.write(f"**Priority:** {complaint[4]}")
            st.write(f"**Location:** {complaint[5]}")
            status = complaint[7]

            if status == "Pending":
                st.warning(f"🟡 Status: {status}")

            elif status == "In Progress":
                st.info(f"🔵 Status: {status}")

            elif status == "Resolved":
                st.success(f"🟢 Status: {status}")

            new_status = st.selectbox(
                "Change Status",
                ["Pending", "In Progress", "Resolved"],
                index=["Pending", "In Progress", "Resolved"].index(complaint[7]),
                key=f"status_{complaint[0]}"
            )

            if st.button(
                "Update Status",
                key=f"btn_{complaint[0]}"
            ):
                update_status(complaint[0], new_status)
                st.success("✅ Status Updated!")
                st.rerun()

            st.write(f"**Created At:** {complaint[8]}")