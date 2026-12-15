
import pandas as pd
import numpy as np

from pathlib import Path
from patient_generator import generate_patients


# Number of patient records
NUMBER_OF_PATIENTS = 10000


def main():

    print("=" * 60)
    print("HOSPITAL PATIENT MANAGEMENT SYSTEM")
    print("=" * 60)

    print("\nGenerating synthetic healthcare data...")


    # Generate patient DataFrame
    df = generate_patients(NUMBER_OF_PATIENTS)


    # Convert date columns to datetime format
    df["Admission_Date"] = pd.to_datetime(
        df["Admission_Date"]
    )

    df["Discharge_Date"] = pd.to_datetime(
        df["Discharge_Date"]
    )


    # Validate dataset
    assert df["Patient_ID"].is_unique

    assert (df["Length_of_Stay"] >= 0).all()

    assert (
        df["Insurance_Coverage"] <= df["Total_Bill"]
    ).all()

    assert np.allclose(
        df["Total_Bill"],
        df["Room_Charges"]
        + df["Treatment_Charges"]
        + df["Medicine_Charges"]
    )

    assert np.allclose(
        df["Patient_Payable"],
        df["Total_Bill"] - df["Insurance_Coverage"]
    )

    discharged = df["Discharge_Date"].notna()

    assert (
        df.loc[discharged, "Discharge_Date"]
        >= df.loc[discharged, "Admission_Date"]
    ).all()

    print("\nData validation successful!")


    # Create datasets folder
    folder = Path(__file__).resolve().parent / "datasets"

    folder.mkdir(exist_ok=True)


    # Create CSV file path
    file_path = folder / "hospital_patients.csv"


    # Save data to CSV
    df.to_csv(file_path, index=False)


    print("\nDataset generated successfully!")

    print("File location:", file_path)

    print("Total records:", df.shape[0])

    print("Total columns:", df.shape[1])


    # Display first five records
    print("\nFIRST FIVE RECORDS")
    print(df.head())


    # Display last five records
    print("\nLAST FIVE RECORDS")
    print(df.tail())


    # Display column names
    print("\nCOLUMN NAMES")
    print(df.columns.tolist())


    # Display dataset information
    print("\nDATASET INFORMATION")
    df.info()


    # Display missing values
    print("\nMISSING VALUES")
    print(df.isnull().sum())


    # Display duplicate records
    print("\nDUPLICATE RECORDS")
    print(df.duplicated().sum())


    # Statistical summary
    print("\nSTATISTICAL SUMMARY")
    print(df.describe())


    # Basic hospital analytics
    print("\nHOSPITAL ANALYTICS")

    print("Total Patients:", len(df))

    print("Average Age:", round(df["Age"].mean(), 2))

    print(
        "Average Hospital Stay:",
        round(df["Length_of_Stay"].mean(), 2),
        "days"
    )

    print(
        "Total Hospital Billing: Rs.",
        round(df["Total_Bill"].sum(), 2)
    )

    print(
        "Average Hospital Bill: Rs.",
        round(df["Total_Bill"].mean(), 2)
    )

    print("\nPatients by Department:")
    print(df["Department"].value_counts())

    print("\nPatients by Gender:")
    print(df["Gender"].value_counts())

    print("\nMost Common Diseases:")
    print(df["Disease"].value_counts().head(10))

    print("\nPatient Status:")
    print(df["Patient_Status"].value_counts())

    print("\nInsurance Distribution:")
    print(df["Insurance"].value_counts())

    print("\nBilling by Department:")
    print(
        df.groupby("Department")["Total_Bill"]
        .sum()
        .sort_values(ascending=False)
    )


if __name__ == "__main__":

    main()
