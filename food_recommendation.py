def get_food_recommendation(medicines):

    food = []

    for med in medicines:

        med = med.lower()

        if med == "paracetamol":
            food.append("💧 Paracetamol: Drink plenty of water.")
            food.append("🍚 Eat light meals if you have fever.")

        elif med == "amoxicillin":
            food.append("🥛 Amoxicillin: Take after food.")
            food.append("🥣 Eat yogurt if recommended by your doctor.")

        elif med == "warfarin":
            food.append("🥬 Warfarin: Avoid sudden changes in spinach, broccoli and other Vitamin K rich foods.")

        elif med == "cetirizine":
            food.append("🍺 Cetirizine: Avoid alcohol.")

        elif med == "metformin":
            food.append("🍽️ Metformin: Take after meals.")

        else:
            food.append(f"🍎 {med.title()}: Follow your doctor's dietary advice.")

    return food