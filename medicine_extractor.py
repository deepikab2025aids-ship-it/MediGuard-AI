def extract_medicines(text):

    known_medicines = [
        "paracetamol",
        "warfarin",
        "aspirin",
        "ibuprofen",
        "amoxicillin"
    ]

    found = []

    text = text.lower()

    for medicine in known_medicines:
        if medicine in text:
            found.append(medicine)

    return found