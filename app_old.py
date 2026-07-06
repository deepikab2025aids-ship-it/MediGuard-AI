from ai_recommendation import get_ai_recommendation
from food_recommendation import get_food_recommendation
from pdf_generator import generate_pdf
from medicine_extractor import extract_medicines
from interaction_checker import check_interaction
import streamlit as st
from ocr_reader import extract_text
from voice_assistant import speak
from medicine_db import get_medicine_info
from tamil_voice import speak_tamil
import tempfile
import os
import sqlite3
import pandas as pd


st.set_page_config(
    page_title="MediGuard AI",
    layout="wide"
)

st.markdown("""
<style>

/* Main App */
.stApp {
    background-color: #0F172A;
    color: white;
}

/* Headings */
h1, h2, h3 {
    color: #14B8A6 !important;
    text-align: center;
}

/* Input Boxes */
.stTextInput input,
.stNumberInput input {
    background-color: #1E293B;
    color: white;
    border: 1px solid #14B8A6;
    border-radius: 10px;
}

/* File Uploader */
[data-testid="stFileUploader"] {
    background-color: #1E293B;
    padding: 15px;
    border-radius: 12px;
}

/* Buttons */
.stButton > button {
    background-color: #14B8A6;
    color: white;
    border-radius: 10px;
    height: 50px;
    width: 100%;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background-color: #0D9488;
}

/* Metrics */
[data-testid="metric-container"] {
    background-color: #1E293B;
    border-radius: 12px;
    padding: 15px;
}

/* DataFrames */
[data-testid="stDataFrame"] {
    background-color: #1E293B;
}

/* Success / Warning Cards */
.stSuccess {
    border-radius: 10px;
}

.stWarning {
    border-radius: 10px;
}

.stError {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

st.title("💊 MediGuard AI")
st.caption("AI Powered Medication Safety Assistant")


# Database Connection
conn = sqlite3.connect("medication.db", check_same_thread=False)
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS prescriptions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    age INTEGER,
    medicine TEXT,
    dosage INTEGER
)
""")
# Create Medicines Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS medicines (
    medicine_name TEXT PRIMARY KEY,
    use TEXT,
    side_effect TEXT,
    schedule TEXT,
    timing TEXT
)
""")

conn.commit()
# Create Reminder Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    medicine TEXT,
    reminder_time TEXT,
    status TEXT
)
""")

conn.commit()

st.header("📷 Prescription Scanner")

uploaded_file = st.file_uploader(
    "Upload Prescription Image",
    type=["png", "jpg", "jpeg"]
)
if uploaded_file:

    file_extension = os.path.splitext(
        uploaded_file.name
    )[1]

    with tempfile.NamedTemporaryFile(
        delete=False,
        
        suffix=file_extension
    ) as tmp:

        tmp.write(uploaded_file.read())
        image_path = tmp.name

    extracted_text = extract_text(image_path)

    st.subheader("📄 Extracted Prescription")
    st.text(extracted_text)

    medicines = extract_medicines(extracted_text)
    result = "No interaction analysis available"
    st.subheader("💊 Detected Medicines")
    st.success(f"Detected Medicines: {', '.join(medicines)}")
    for med in medicines:

        info = get_medicine_info(med)

        if info:

           st.info(f"""
    💊 {med.upper()}

    📌 Use:
    {info.get('use', 'Not Available')}

    ⚠️ Side Effect:
    {info.get('side_effect', 'Not Available')}

    ⏰ Schedule:
    {info.get('schedule', 'Not Available')}

    🍽️ Take:
    {info.get('timing', 'Not Available')}
    """)
    
    if len(medicines) >= 2:
       st.write("Medicine 1:", medicines[0])
       st.write("Medicine 2:", medicines[1])

    test_result = check_interaction(
        "paracetamol",
        "warfarin"
    )

    st.write("Test:", test_result)

    if len(medicines) >= 2:

        result = check_interaction(
            medicines[0],
            medicines[1]
        )

        st.subheader("⚠️ Interaction Analysis")
        st.write(result)

        risk_score = 0

        if "Dangerous" in result:
            risk_score += 70

        st.metric("🚨 Risk Score", f"{risk_score}%")
        st.subheader("🤖 AI Health Recommendations")

        recommendations = get_ai_recommendation(medicines)

        for rec in recommendations:
            st.success(rec)
        st.subheader("🍎 Food Recommendations")

        foods = get_food_recommendation(medicines)

        for item in foods:
            st.info(item)



st.subheader("🌐 Prescription Voice Explanation")

language = st.selectbox(
    "Choose Language",
    ["English", "Tamil"]
)

if uploaded_file and st.button("🔊 Explain Prescription"):

    voice_message = ""

    for med in medicines:

        info = get_medicine_info(med)
        if info:
            if language == "Tamil":

                voice_message += f"""
மருந்து: {med}

பயன்பாடு:
{info.get('use', 'தகவல் இல்லை')}

பக்க விளைவுகள்:
{info.get('side_effect', 'தகவல் இல்லை')}

எடுத்துக்கொள்ள வேண்டிய நேரம்:
{info.get('schedule', 'தகவல் இல்லை')}

வழிமுறை:
{info.get('timing', 'தகவல் இல்லை')}
"""


            else:

                voice_message += f"""
Medicine: {med}

Use:
{info.get('use', 'Not Available')}

Side Effects:
{info.get('side_effect', 'Not Available')}

Schedule:
{info.get('schedule', 'Not Available')}

Instructions:
{info.get('timing', 'Not Available')}
"""
        
    if len(medicines) >= 2:
        voice_message += f"\nInteraction Result: {result}"

    if language == "Tamil":
        speak_tamil(voice_message)
    else:
        speak(voice_message)
st.header("Patient Details")

name = st.text_input("Patient Name")
age = st.number_input("Age", min_value=1)

medicine1 = st.text_input("Medicine 1")
medicine2 = st.text_input("Medicine 2")

dosage = st.number_input(
    "Dosage (mg)",
    min_value=0
)
st.header("⏰ Medicine Reminder")

reminder_medicine = st.text_input("Medicine for Reminder")

reminder_time = st.time_input("Reminder Time")
if st.button("➕ Save Reminder"):

    cursor.execute("""
    INSERT INTO reminders
    (patient_name, medicine, reminder_time, status)
    VALUES (?, ?, ?, ?)
    """, (
         name,
         reminder_medicine,
         str(reminder_time),
         "Pending"
        ))
       
    conn.commit()

    st.success("✅ Reminder Saved Successfully")
if st.button("💾 Save Prescription"):

    if uploaded_file:

        cursor.execute("""
        INSERT INTO prescriptions
        (patient_name, age, medicine, dosage)
        VALUES (?, ?, ?, ?)
        """, (
            name,
            age,
            ", ".join(medicines),
            dosage
        ))

        conn.commit()

        st.success("✅ Prescription Saved Successfully")
        pdf_file = generate_pdf(
            name,
            age,
            ", ".join(medicines),
            dosage,
            result
        )

        with open(pdf_file, "rb") as file:
            st.download_button(
                label="📄 Download Report",
                data=file,
                file_name=pdf_file,
                mime="application/pdf"
            )

    else:
        st.warning("⚠️ Please upload a prescription first.")

    

        

st.header("📊 Dashboard")

col1, col2 = st.columns(2)

total_prescriptions = pd.read_sql_query(
    "SELECT COUNT(*) as count FROM prescriptions",
    conn
)

with col1:
    st.metric(
        "📄 Total Prescriptions",
        int(total_prescriptions["count"][0])
    )

with col2:
    st.metric(
        "👥 Total Patients",
        int(total_prescriptions["count"][0])
    )
st.header("📋 Patient History")

if st.button("Show History"):

    df = pd.read_sql_query(
        "SELECT * FROM prescriptions",
        conn
    )

    st.dataframe(df)
st.header("⏰ Reminder History")

reminder_df = pd.read_sql_query(
    "SELECT * FROM reminders",
    conn
)

st.dataframe(reminder_df)


for index, row in reminder_df.iterrows():

    if row["status"] == "Pending":

        if st.button(
            f"✅ Mark {row['medicine']} as Taken",
            key=row["id"]
        ):

            cursor.execute(
                """
                UPDATE reminders
                SET status='Taken'
                WHERE id=?
                """,
                (row["id"],)
            )

            conn.commit()

            st.success("Medicine marked as Taken")
            st.rerun()