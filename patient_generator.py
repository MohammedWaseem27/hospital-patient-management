
import random
import pandas as pd

from utilities import (
    fake,
    BLOOD_GROUPS,
    DEPARTMENTS,
    ROOM_CHARGES,
    generate_name,
    generate_age,
    generate_location,
    generate_body_details,
    calculate_bmi,
    generate_disease,
    generate_dates,
    generate_room,
    generate_treatment_cost,
    generate_insurance,
    generate_patient_status
)


# Generate fictional doctors for each department
def generate_doctors():

    doctors = {}

    doctor_number = 101

    for department in DEPARTMENTS:

        doctors[department] = []

        for i in range(5):

            doctor = {
                "Doctor_ID": f"DOC{doctor_number}",
                "Doctor_Name": "Dr. " + fake.name()
            }

            doctors[department].append(doctor)

            doctor_number += 1

    return doctors


# Create doctor records
DOCTORS = generate_doctors()


# Generate a single patient record
def generate_patient(patient_number):

    # Patient information
    patient_id = f"PAT{patient_number:05d}"

    gender = random.choice(["Male", "Female"])

    patient_name = generate_name(gender)

    age = generate_age()

    blood_group = random.choices(
        BLOOD_GROUPS,
        weights=[22, 2, 32, 2, 30, 2, 9, 1],
        k=1
    )[0]

    city, state = generate_location()


    # Physical information
    height, weight = generate_body_details(gender)

    bmi = calculate_bmi(height, weight)


    # Disease and department
    department, disease = generate_disease()


    # Assign a doctor from the correct department
    doctor = random.choice(DOCTORS[department])


    # Admission details
    admission_type = random.choices(
        ["Emergency", "Elective", "Urgent"],
        weights=[30, 50, 20],
        k=1
    )[0]

    admission_date, discharge_date, length_of_stay = (
        generate_dates()
    )


    # Room details
    room_type = generate_room()

    room_cost = ROOM_CHARGES[room_type] * length_of_stay


    # Treatment charges
    treatment_cost = generate_treatment_cost(department)


    # Medicine charges
    medicine_cost = random.randint(300, 1500) * length_of_stay


    # Total hospital bill
    total_bill = round(
        room_cost + treatment_cost + medicine_cost, 2
    )


    # Insurance information
    insurance, provider, coverage, patient_payable = (
        generate_insurance(total_bill)
    )


    # Payment status
    if discharge_date is None:

        payment_status = random.choice(
            ["Pending", "Partially Paid"]
        )

    else:

        payment_status = random.choices(
            ["Paid", "Pending", "Partially Paid"],
            weights=[80, 10, 10],
            k=1
        )[0]


    # Patient outcome
    patient_status = generate_patient_status(discharge_date)


    # Store all information in a dictionary
    patient = {
        "Patient_ID": patient_id,
        "Patient_Name": patient_name,
        "Age": age,
        "Gender": gender,
        "Blood_Group": blood_group,
        "City": city,
        "State": state,
        "Height_cm": height,
        "Weight_kg": weight,
        "BMI": bmi,
        "Disease": disease,
        "Department": department,
        "Doctor_ID": doctor["Doctor_ID"],
        "Doctor_Name": doctor["Doctor_Name"],
        "Admission_Type": admission_type,
        "Admission_Date": admission_date,
        "Discharge_Date": discharge_date,
        "Length_of_Stay": length_of_stay,
        "Room_Type": room_type,
        "Room_Charges": room_cost,
        "Treatment_Charges": treatment_cost,
        "Medicine_Charges": medicine_cost,
        "Total_Bill": total_bill,
        "Insurance": insurance,
        "Insurance_Provider": provider,
        "Insurance_Coverage": coverage,
        "Patient_Payable": patient_payable,
        "Payment_Status": payment_status,
        "Patient_Status": patient_status
    }

    return patient


# Generate multiple patient records
def generate_patients(number_of_patients):

    patients = []

    for i in range(1, number_of_patients + 1):

        patient = generate_patient(i)

        patients.append(patient)

    df = pd.DataFrame(patients)

    return df
