import requests


def get_medicine_api(medicine):

    try:

        url = f"https://dailymed.nlm.nih.gov/dailymed/services/v2/spls.json?drug_name={medicine}"

        response = requests.get(url)

        data = response.json()

        if "data" in data and len(data["data"]) > 0:

            return {
                "use": "Medicine information found",
                "side_effect": "Refer doctor before use",
                "schedule": "As prescribed",
                "timing": "Follow doctor's advice"
            }

        else:

            return None

    except Exception:

        return None