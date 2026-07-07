import streamlit as st
import folium
from streamlit_folium import st_folium
from streamlit_geolocation import streamlit_geolocation
from utils.file_handler import save_uploaded_file
from database.db import add_complaint, get_all_complaints


def complaint_page():

    st.header("📝 Smart Complaint Form")

    st.write("Please provide the details below to report a city issue.")

    with st.form("complaint_form"):

        title = st.text_input(
            "Complaint Title",
            placeholder="Example: Large pothole near bus stop"
        )

        description = st.text_area(
            "Describe the Problem",
            placeholder="Briefly explain the issue..."
        )

        category = st.selectbox(
            "Select Problem Type",
            [
                "Road Damage",
                "Street Light",
                "Garbage / Waste",
                "Water Leakage",
                "Water Logging",
                "Drainage Problem",
                "Overgrown Trees",
                "Traffic Signal Issue",
                "Construction Issue",
                "Stray Animals",
                "Electric Pole Damage",
                "Public Property Damage",
                "Other"
            ]
        )

        priority = st.radio(
            "Priority",
            ["Low", "Medium", "High"],
            horizontal=True
        )

        st.subheader("📍 Problem Location")

        location_option = st.radio(
            "Choose Location Method",
            [
                "🧭 Use My Current Location",
                "✍️ Enter Address Manually"
            ]
        )

        latitude = None
        longitude = None

        if location_option == "🧭 Use My Current Location":

            location = streamlit_geolocation()

            if location:

                latitude = location["latitude"]
                longitude = location["longitude"]

                st.success("📍 Current Location Found")

                st.write("Latitude:", latitude)
                st.write("Longitude:", longitude)

                location = f"{latitude}, {longitude}"

            else:

                st.info("Click 'Allow' when your browser asks for location permission.")
                location = "Current Location"

        else:

            location = st.text_input(
                "Problem Address",
                placeholder="Example: Near Government Hospital"
            )

        image = st.file_uploader(
            "📷 Upload Problem Photo",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button("🚀 Submit Complaint")

    if submit:

        image_name = save_uploaded_file(image)

        add_complaint(
            title,
            description,
            category,
            priority,
            location,
            latitude,
            longitude,
            image_name
        )

        st.success("✅ Complaint Submitted Successfully!")

    st.divider()

    st.subheader("📋 Submitted Complaints")

    complaints = get_all_complaints()

    if len(complaints) == 0:
        st.info("No complaints submitted yet.")

    for complaint in complaints:

        with st.expander(f"Complaint #{complaint[0]} - {complaint[1]}"):

            st.write(f"**Description:** {complaint[2]}")
            st.write(f"**Category:** {complaint[3]}")
            st.write(f"**Priority:** {complaint[4]}")
            st.write(f"**Location:** {complaint[5]}")
            if complaint[6]:
                st.image(complaint[6], width=300)
            else:
                st.write("No image uploaded.")
            st.write(f"**Status:** {complaint[7]}")
            st.write(f"**Created At:** {complaint[8]}")