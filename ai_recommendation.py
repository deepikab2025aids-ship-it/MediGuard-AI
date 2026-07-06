def get_ai_recommendation(medicines):

    recommendations = []

    for med in medicines:

        med = med.lower()

        if med == "paracetamol":
            recommendations.append(
                "💧 Drink plenty of water while taking Paracetamol."
            )

        elif med == "amoxicillin":
            recommendations.append(
                "💊 Complete the full antibiotic course even if you feel better."
            )

        elif med == "warfarin":
            recommendations.append(
                "🥗 Avoid sudden changes in Vitamin K rich foods."
            )

        elif med == "cetirizine":
            recommendations.append(
                "😴 May cause drowsiness. Avoid driving."
            )

        elif med == "metformin":
            recommendations.append(
                "🍽️ Take after food to reduce stomach upset."
            )

        else:
            recommendations.append(
                f"✔ Follow your doctor's instructions while taking {med.title()}."
            )

    recommendations.append(
        "🚰 Stay hydrated."
    )

    recommendations.append(
        "⏰ Take medicines on time."
    )

    recommendations.append(
        "👨‍⚕️ Consult your doctor if symptoms worsen."
    )

    return recommendations