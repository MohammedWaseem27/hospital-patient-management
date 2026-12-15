
import random
import numpy as np
from faker import Faker
from datetime import date, timedelta

fake = Faker("en_IN")

# Random seed for reproducible data
random.seed(42)
np.random.seed(42)
Faker.seed(42)


# Indian cities and states
CITIES = {
    "Hyderabad": "Telangana",
    "Warangal": "Telangana",
    "Bangalore": "Karnataka",
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Chennai": "Tamil Nadu",
    "Delhi": "Delhi",
    "Kolkata": "West Bengal",
    "Vijayawada": "Andhra Pradesh",
    "Kochi": "Kerala"
}


# Blood groups
BLOOD_GROUPS = [
    "A+", "A-", "B+", "B-",
    "O+", "O-", "AB+", "AB-"
]


# Departments and corresponding diseases
DEPARTMENTS = {
    "General Medicine": [
        "Viral Fever",
        "Dengue",
        "Malaria",
        "Typhoid"
    ],

    "Cardiology": [
        "Hypertension",
        "Heart Attack",
        "Coronary Artery Disease"
    ],

    "Neurology": [
        "Migraine",
        "Epilepsy",
        "Stroke"
    ],

    "Orthopedics": [
        "Fracture",
        "Arthritis",
        "Back Pain"
    ],

    "Endocrinology": [
        "Diabetes",
        "Thyroid Disorder"
    ],

    "Pulmonology": [
        "Asthma",
        "Pneumonia",
        "Bronchitis"
    ],

    "Gastroenterology": [
        "Gastritis",
        "Food Poisoning",
        "Liver Disease"
    ],

    "Nephrology": [
        "Kidney Stones",
        "Kidney Disease"
    ],

    "Dermatology": [
        "Skin Infection",
        "Psoriasis",
        "Eczema"
    ],

    "Oncology": [
        "Lung Cancer",
        "Breast Cancer",
        "Blood Cancer"
    ]
}


# Room types and daily charges in INR
ROOM_CHARGES = {
    "General Ward": 1500,
    "Semi-Private": 3000,
    "Private Room": 5000,
    "Deluxe Room": 8000,
    "ICU": 15000
}


# Insurance companies
INSURANCE_PROVIDERS = [
    "Star Health",
    "HDFC ERGO",
    "ICICI Lombard",
    "Care Health",
    "Niva Bupa",
    "Bajaj Allianz",
    "New India Assurance"
]


# Simulated treatment cost range by department
TREATMENT_COSTS = {
    "General Medicine": (2000, 15000),
    "Cardiology": (15000, 150000),
    "Neurology": (10000, 80000),
    "Orthopedics": (5000, 100000),
    "Endocrinology": (2000, 20000),
    "Pulmonology": (5000, 40000),
    "Gastroenterology": (3000, 35000),
    "Nephrology": (10000, 100000),
    "Dermatology": (1000, 10000),
    "Oncology": (20000, 200000)
}


# Generate patient name
def generate_name(gender):

    if gender == "Male":
        return fake.first_name_male() + " " + fake.last_name()

    return fake.first_name_female() + " " + fake.last_name()


# Generate patient age
def generate_age():

    age = np.random.normal(45, 18)

    return int(np.clip(age, 18, 95))


# Generate city and state
def generate_location():

    city = random.choice(list(CITIES.keys()))

    return city, CITIES[city]


# Generate height and weight
def generate_body_details(gender):

    if gender == "Male":
        height = np.random.normal(170, 8)
    else:
        height = np.random.normal(158, 7)

    height = round(float(np.clip(height, 140, 200)), 1)

    bmi = float(np.clip(np.random.normal(25, 4), 16, 42))

    weight = round(bmi * (height / 100) ** 2, 1)

    return height, weight


# Calculate BMI
def calculate_bmi(height, weight):

    return round(weight / (height / 100) ** 2, 2)


# Generate department and disease
def generate_disease():

    department = random.choices(
        list(DEPARTMENTS.keys()),
        weights=[25, 12, 8, 12, 10, 9, 8, 6, 6, 4],
        k=1
    )[0]

    disease = random.choice(DEPARTMENTS[department])

    return department, disease


# Generate admission and discharge dates
def generate_dates():

    today = date.today()

    start_date = date(2024, 1, 1)

    total_days = (today - start_date).days

    admission_date = start_date + timedelta(
        days=random.randint(0, total_days - 1)
    )

    planned_stay = random.randint(1, 20)

    expected_discharge = admission_date + timedelta(
        days=planned_stay
    )

    if expected_discharge > today:

        discharge_date = None

        length_of_stay = (today - admission_date).days

    else:

        discharge_date = expected_discharge

        length_of_stay = planned_stay

    return admission_date, discharge_date, length_of_stay


# Generate room type
def generate_room():

    return random.choices(
        list(ROOM_CHARGES.keys()),
        weights=[45, 25, 18, 8, 4],
        k=1
    )[0]


# Generate treatment cost
def generate_treatment_cost(department):

    minimum, maximum = TREATMENT_COSTS[department]

    return random.randint(minimum, maximum)


# Generate insurance details
def generate_insurance(total_bill):

    insurance = random.choices(
        ["Yes", "No"],
        weights=[65, 35],
        k=1
    )[0]

    if insurance == "Yes":

        provider = random.choice(INSURANCE_PROVIDERS)

        coverage = round(
            total_bill * random.uniform(0.50, 0.90), 2
        )

    else:

        provider = "Not Applicable"

        coverage = 0.0

    patient_payable = round(total_bill - coverage, 2)

    return insurance, provider, coverage, patient_payable


# Generate patient status
def generate_patient_status(discharge_date):

    if discharge_date is None:

        return "Under Treatment"

    return random.choices(
        ["Recovered", "Improved", "Referred", "Deceased"],
        weights=[78, 16, 5, 1],
        k=1
    )[0]
