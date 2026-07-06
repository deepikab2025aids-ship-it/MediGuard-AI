import google.generativeai as genai

# 👇 Unga Gemini API Key
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


def extract_medicines_ai(text):

    prompt = f"""
You are a medical AI.

Extract ONLY the medicine names from the prescription below.

Rules:
- Return only medicine names.
- Ignore dosage like 500mg, 650mg.
- Ignore doctor name.
- Ignore patient name.
- Ignore dates.
- Return one medicine per line.

Prescription:
{text}
"""

    try:
        response = model.generate_content(prompt)
    except Exception as e:
        return [f"Gemini Error: {e}"]
    medicines = []

    for line in response.text.split("\n"):

        line = line.strip()

    # Remove markdown and bullets
        line = line.replace("*", "")
        line = line.replace("-", "")
        line = line.replace("`", "")

        if line != "":
           medicines.append(line)

    return medicines
def get_all_medicine_details(medicines, language="English"):

    medicine_list = "\n".join([f"- {m}" for m in medicines])

    if language == "Tamil":

        prompt = f"""
நீங்கள் ஒரு அனுபவம் வாய்ந்த மருந்தாளர்.

கீழே உள்ள அனைத்து மருந்துகளையும் தமிழில் விளக்கவும்.

{medicine_list}

ஒவ்வொரு மருந்துக்கும் கீழே உள்ள வடிவத்தை மட்டும் பயன்படுத்தவும்:

மருந்து:
...

பயன்பாடு:
...

பக்க விளைவுகள்:
...

எடுத்துக்கொள்ளும் முறை:
...

எப்போது எடுத்துக்கொள்ள வேண்டும்:
...
"""

    elif language == "Thanglish":

        prompt = f"""
Explain ALL these medicines in Thanglish.

Medicines:

{medicine_list}

For EACH medicine use this format only:

Marundhu:
...

Payanpadhu:
...

Pakka Vilaivugal:
...

Edukkum Murai:
...

Eppo Edukkanum:
...
"""

    else:

        prompt = f"""
You are an experienced pharmacist.

Explain ALL these medicines.

Medicines:

{medicine_list}

For EACH medicine use this format only:

Medicine:
...

Use:
...

Side Effects:
...

Schedule:
...

Timing:
...
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"Unable to fetch medicine details.\n\nError: {e}"
def analyze_medicine_risk(medicines, language="English"):

    medicine_list = "\n".join([f"- {m}" for m in medicines])

    if language == "Tamil":

        prompt = f"""
நீங்கள் ஒரு அனுபவம் வாய்ந்த மருந்தாளர்.

கீழே உள்ள மருந்துகளை முழுமையாக ஆய்வு செய்யவும்.

{medicine_list}

தமிழில் மட்டும் பதில் அளிக்கவும்.

இந்த வடிவத்தை மட்டும் பயன்படுத்தவும்:

🚨 ஆபத்து நிலை:
...

💊 மருந்து தொடர்புகள்:
...

⚠ கவனிக்க வேண்டியவை:
...

🍽 உணவு ஆலோசனை:
...

👨‍⚕ மருத்துவர் ஆலோசனை:
...
"""

    elif language == "Thanglish":

        prompt = f"""
You are an experienced pharmacist.

Analyze these medicines:

{medicine_list}

Reply ONLY in Thanglish.

Format:

Risk Level:
...

Medicine Interaction:
...

Precautions:
...

Food Advice:
...

Doctor Advice:
...
"""

    else:

        prompt = f"""
You are an experienced clinical pharmacist.

Analyze the following medicines:

{medicine_list}

Give ONLY this format:

🚨 Risk Level:
...

💊 Drug Interaction:
...

⚠ Precautions:
...

🍎 Food Advice:
...

👨‍⚕ Doctor Advice:
...
"""

    try:

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"Unable to analyze medicine risk.\n\nError:\n{e}"