def check_interaction(medicine1, medicine2):

    medicine1 = medicine1.strip().lower()
    medicine2 = medicine2.strip().lower()

    dangerous_pairs = [
    ("aspirin", "warfarin"),
    ("ibuprofen", "aspirin"),
    ("paracetamol", "alcohol"),
    ("paracetamol", "warfarin")
]

    if (medicine1, medicine2) in dangerous_pairs or \
       (medicine2, medicine1) in dangerous_pairs:
        return "❌ Dangerous Drug Interaction"

    return "✅ No Interaction Found"