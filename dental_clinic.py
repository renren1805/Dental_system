import datetime
from collections import deque

# ------------------------------
# DATA STORAGE (In-Memory)
# ------------------------------

patients_mfc = []
dentists_mfc = [
    {"id": 1, "name": "Dr. Santos", "availability": ["Mon", "Wed", "Fri"], "services": {"Cleaning": 500, "Extraction": 1500}},
    {"id": 2, "name": "Dr. Cruz", "availability": ["Tue", "Thu", "sat"], "services": {"Braces": 25000, "Filling": 1200}},
]

appointments_mfc = []
messages_mfc = deque()  # queue for messaging
billing_records_mfc = []

# ------------------------------
# HELPER ALGORITHMS
# ------------------------------

def bubble_sort_by_name(records):
    n_mfc = len(records)
    
    for i in range(n_mfc):
        for j in range(0, n_mfc - i - 1):
            if records[j]["name"] > records[j + 1]["name"]:
                records[j], records[j + 1] = records[j + 1], records[j]
    return records

def bubble_sort_by_grade(records):
    return sorted(records, key=lambda x: x.get("grade", 0), reverse=True)

def binary_search_by_id(records, target_id):
    low, high = 0, len(records) - 1
    while low <= high:
        mid = (low + high) // 2
        if records[mid]["id"] == target_id:
            return records[mid]
        elif records[mid]["id"] < target_id:
            low = mid + 1
        else:
            high = mid - 1
    return None

# ------------------------------
# PATIENT MANAGEMENT
# ------------------------------

def add_patient():
    print("\n--- ADD PATIENT ---")
    pid = int(input("Enter patient ID: "))
    name = input("Enter patient name: ")
    age = int(input("Enter age: "))
    condition = input("Initial condition/notes: ")

    patients_mfc.append({"id": pid, "name": name, "age": age, "condition": condition})
    print("Patient added successfully!")

def view_patients():
    print("\n--- PATIENT LIST (Sorted Alphabetically) ---")
    sorted_list = bubble_sort_by_name(patients_mfc)
    for p in sorted_list:
        print(f"ID: {p['id']} | {p['name']} | Age: {p['age']} | Notes: {p['condition']}")

def search_patient():
    print("\n--- SEARCH PATIENT BY ID ---")
    pid = int(input("Enter patient ID: "))

    sorted_patients = sorted(patients_mfc, key=lambda x: x["id"])
    result = binary_search_by_id(sorted_patients, pid)

    if result:
        print("Patient Found:", result)
    else:
        print("Patient not found.")

def delete_patient():
    print("\n--- DELETE PATIENT ---")
    pid = int(input("Enter patient ID to delete: "))
    for p in patients_mfc:
        if p["id"] == pid:
            patients_mfc.remove(p)
            print("Patient removed.")
            return
    print("Patient not found.")

# ------------------------------
# DENTIST & SERVICES
# ------------------------------

def view_dentists():
    print("\n--- DENTISTS & AVAILABILITY ---")
    for d in dentists_mfc:
        print(f"{d['id']} - {d['name']} | Days: {', '.join(d['availability'])}")
        print(" Services & Prices:")
        for s, price in d["services"].items():
            print(f"   - {s}: ₱{price}")

# ------------------------------
# APPOINTMENT SYSTEM
# ------------------------------

def book_appointment():
    print("\n--- BOOK APPOINTMENT ---")
    pid = int(input("Patient ID: "))
    patient = binary_search_by_id(sorted(patients_mfc, key=lambda x: x["id"]), pid)

    if not patient:
        print("Patient does not exist!")
        return

    view_dentists()
    did = int(input("Choose Dentist ID: "))
    dentist = next((d for d in dentists_mfc if d["id"] == did), None)

    if not dentist:
        print("Dentist not found!")
        return

    day = input("Preferred Day (Mon-Sun): ")
    if day not in dentist["availability"]:
        print("Dentist not available that day!")
        return

    time = input("Enter time (e.g., 10:00 AM): ")

    # Check conflict
    for appt in appointments_mfc:
        if appt["dentist_id"] == did and appt["day"] == day and appt["time"] == time:
            print("❌ Time slot already booked!")
            return

    appointments_mfc.append({
        "patient_id": pid,
        "dentist_id": did,
        "day": day,
        "time": time
    })

    print("Appointment successfully booked!")

def view_appointments():
    print("\n--- ALL APPOINTMENTS ---")
    for a in appointments_mfc:
        p = next((x for x in patients_mfc if x["id"] == a["patient_id"]), None)
        d = next((x for x in dentists_mfc if x["id"] == a["dentist_id"]), None)
        print(f"{p['name']} → {d['name']} on {a['day']} at {a['time']}")

# ------------------------------
# MESSAGING SYSTEM
# ------------------------------

def message_dentist():
    print("\n--- MESSAGE DENTIST ---")
    text = input("Enter your message: ")
    messages_mfc.append(text)
    print("Message sent!")

def view_messages():
    print("\n--- DENTIST MESSAGES (Queue) ---")
    while messages_mfc:
        print("Message:", messages_mfc.popleft())

# ------------------------------
# BILLING SYSTEM
# ------------------------------

def generate_bill():
    print("\n--- BILLING ---")
    pid = int(input("Enter Patient ID: "))

    patient = next((p for p in patients_mfc if p["id"] == pid), None)
    if not patient:
        print("Patient not found.")
        return

    view_dentists()
    did = int(input("Choose Dentist ID: "))
    dentist = next((d for d in dentists_mfc if d["id"] == did), None)

    print("\nAvailable Services:")
    for s in dentist["services"]:
        print(f" - {s}")

    service = input("Enter service: ")

    if service not in dentist["services"]:
        print("Invalid service.")
        return

    amount = dentist["services"][service]

    bill = {
        "patient": patient["name"],
        "dentist": dentist["name"],
        "service": service,
        "amount": amount,
        "date": str(datetime.date.today())
    }

    billing_records_mfc.append(bill)
    print("\n--- INVOICE ---")
    print(bill)

def view_bills():
    print("\n--- BILLING RECORDS ---")
    for b in billing_records_mfc:
        print(b)

# ------------------------------
# MAIN MENU
# ------------------------------

def main():
    while True:
        print("""
===============================
   DENTAL CLINIC SYSTEM - CLI
===============================
1. Add Patient
2. View Patients
3. Search Patient
4. Delete Patient
5. View Dentists
6. Book Appointment
7. View Appointments
8. Message Dentist
9. View Dentist Messages
10. Create Billing
11. View Billing Records
0. EXIT
""")

        choice = input("Choose option: ")

        if choice == "1": add_patient()
        elif choice == "2": view_patients()
        elif choice == "3": search_patient()
        elif choice == "4": delete_patient()
        elif choice == "5": view_dentists()
        elif choice == "6": book_appointment()
        elif choice == "7": view_appointments()
        elif choice == "8": message_dentist()
        elif choice == "9": view_messages()
        elif choice == "10": generate_bill()
        elif choice == "11": view_bills()
        elif choice == "0":
            print("Exiting system...")
            break
        else:
            print("Invalid choice!")

main()