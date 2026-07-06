import sqlite3


conn = sqlite3.connect("medication.db")

cursor = conn.cursor()


cursor.execute("""
INSERT OR REPLACE INTO medicines
(medicine_name, use, side_effect, schedule, timing)

VALUES
(
'paracetamol',
'Fever and pain relief',
'Nausea',
'Twice daily',
'After food'
)
""")


cursor.execute("""
INSERT OR REPLACE INTO medicines
(medicine_name, use, side_effect, schedule, timing)

VALUES
(
'warfarin',
'Blood thinner',
'Bleeding risk',
'As prescribed',
'Consult doctor'
)
""")


conn.commit()

print("Medicine data added")