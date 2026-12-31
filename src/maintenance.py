import csv


def load_equipment(filename="equipment.csv"):
    equipment = []

    with open(filename, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if not row.get("equipment_id"):
                continue

            equipment.append({
                "equipment_id": row["equipment_id"],
                "equipment_name": row["equipment_name"],
                "reported_issue": row["reported_issue"],
                "status": row["status"]
            })

    return equipment


def generate_equipment_summary(equipment):
    faulty = [
        machine for machine in equipment
        if machine["status"].strip().lower() == "faulty"
    ]

    repaired = [
        machine for machine in equipment
        if machine["status"].strip().lower() == "repaired"
    ]

    return {
        "tracked_equipment": len(equipment),
        "faulty_equipment": len(faulty),
        "repaired_equipment": len(repaired)
    }
