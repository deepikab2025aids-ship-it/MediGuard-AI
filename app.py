import sqlite3
import pandas as pd
import streamlit as st
import tempfile
import os

from ocr_reader import extract_text

from interaction_checker import check_interaction
from ai_recommendation import get_ai_recommendation
from food_recommendation import get_food_recommendation
from voice_assistant import speak
from tamil_voice import speak_tamil

from pdf_generator import generate_pdf, generate_scan_report

from gemini_extractor import (
    extract_medicines_ai,
    get_all_medicine_details,
    analyze_medicine_risk
)
st.set_page_config(
    page_title="MediGuard AI",
    layout="wide"
)
conn = sqlite3.connect(
    "medication.db",
    check_same_thread=False
)

cursor = conn.cursor()

st.title("💊 MediGuard AI")


page = st.sidebar.selectbox(
    "Choose Page",
    [
    "Home",
    "Dashboard",
    "Prescription Scanner",
    "Reminder",
    "History",
    "Reports"
    ]
)


if page == "Home":

    st.write("Welcome to MediGuard AI 👋")

    st.write("""
    Choose a page from left menu
    """)


elif page == "Dashboard":

    st.header("📊 Dashboard")

    st.metric(
        "Total Prescriptions",
        0
    )

    st.metric(
        "Total Reminders",
        0
    )


elif page == "Reminder":

    st.header("⏰ Reminder")

    medicine = st.text_input(
        "Medicine Name"
    )

    time = st.time_input(
        "Reminder Time"
    )

    if st.button("Save Reminder"):

        cursor.execute(
            """
            INSERT INTO reminders
            (medicine, reminder_time, status)
            VALUES (?, ?, ?)
            """,
            (
                medicine,
                str(time),
                "Pending"
            )
        )

        conn.commit()

        st.success("✅ Reminder Saved")

    st.subheader("📋 Reminder History")

    reminder_data = pd.read_sql_query(
        "SELECT * FROM reminders",
        conn
    )

    st.dataframe(reminder_data)
elif page == "Prescription Scanner":

    st.header("📷 Prescription Scanner")

    uploaded_file = st.file_uploader(
        "Upload Prescription Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        st.image(
            uploaded_file,
            caption="Uploaded Prescription"
        )

        file_extension = os.path.splitext(
            uploaded_file.name
        )[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=file_extension
        ) as tmp:

            tmp.write(
                uploaded_file.read()
            )

            image_path = tmp.name

        extracted_text = extract_text(image_path)

        st.subheader("📄 Extracted Text")

        st.write(extracted_text)

        medicines = extract_medicines_ai(
            extracted_text
        )
        st.subheader("💊 Detected Medicines")

        st.success(
            medicines
        )
        st.subheader("🌐 Language")

        language = st.selectbox(
            "Choose Language",
            [
                "English",
                "Tamil",
                "Thanglish"
            ]
        )

        st.subheader("💊 Medicine Details")

        try:

            details = get_all_medicine_details(
                medicines,
                language
            )

            st.info(details)

        except Exception as e:

            st.error(f"Medicine Details Error: {e}")
        if len(medicines) >= 2:

            result = check_interaction(
                medicines[0],
                medicines[1]
            )

            st.subheader(
                "⚠️ Interaction Analysis"
            )

            st.warning(result)
        st.subheader("🚨 AI Risk Analysis")

        risk = analyze_medicine_risk(
           medicines,
           language
        )

        st.warning(risk)

        st.subheader(
            "🤖 AI Health Recommendations"
        )
        st.success("Reached AI Recommendation")

        recommendations = get_ai_recommendation(
            medicines
        )

        for rec in recommendations:

            st.success(rec)

        st.subheader(
            "🍎 Food Recommendations"
        )

        foods = get_food_recommendation(
            medicines
        )

        for food in foods:

            st.info(food)
        st.subheader("🔊 Voice Explanation")

        
        if st.button("🔊 Explain Prescription"):

            voice_message = ""

            for med in medicines:

                details = get_medicine_details(med, language)

                if language == "Tamil":

                    voice_message += f"""
மருந்து: {med}

{details}

"""

                elif language == "Thanglish":

                    voice_message += f"""
Marundhu: {med}

{details}

"""

                else:

                    voice_message += f"""
Medicine: {med}

{details}

"""

            if voice_message:

                st.write(voice_message)

                if language == "Tamil":

                    speak_tamil(voice_message)

                else:

                    speak(voice_message)

                st.success("✅ Voice Explanation Completed")
        st.subheader("📄 PDF Report")

        if st.button("📄 Generate PDF"):

            details_list = []

            for med in medicines:

                details = get_medicine_details(med, language)

                details_list.append(details)

            pdf_file = generate_scan_report(
                "Medicine_Report.pdf",
                medicines,
                details_list
            )

            with open(pdf_file, "rb") as file:

                st.download_button(
                    label="📥 Download Report",
                    data=file,
                    file_name="Medicine_Report.pdf",
                    mime="application/pdf"
                )

            st.success("✅ PDF Generated Successfully")
        
elif page == "History":

    st.header("📋 Patient History")

    history = pd.read_sql_query(
        "SELECT * FROM prescriptions",
        conn
    )


    st.dataframe(history)
elif page == "Reports":

    st.header("📄 Reports")

    st.write(
        "PDF reports will appear here"
    )