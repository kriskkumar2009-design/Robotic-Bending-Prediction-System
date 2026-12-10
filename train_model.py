
import pandas as pd
from pathlib import Path

# Find the project and dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "ML_data_Load_Unload_2in_test.xlsx"

# Load the Excel spreadsheet
df = pd.read_excel(DATA_FILE, header=None)

# Identify the measurement locations
locations = pd.to_numeric(df.iloc[5:, 0]).reset_index(drop=True)

records = []

# Process both data sections
sections = {
    "Unloaded Shape": 1,
    "Springback Profile": 29
}

for profile_type, start_col in sections.items():

    # Read the offset and displacement headers
    offsets = df.iloc[2, start_col:start_col + 28].ffill().tolist()
    displacements = df.iloc[4, start_col:start_col + 28].tolist()

    # Process all 28 measurement columns
    for col in range(28):

        offset = float(str(offsets[col]).replace("in", ""))
        displacement = float(
            str(displacements[col]).replace("in", "")
        )

        measurements = pd.to_numeric(
            df.iloc[5:, start_col + col]
        ).reset_index(drop=True)

        for i in range(len(locations)):
            records.append({
                "location_m": locations[i],
                "offset_in": offset,
                "initial_displacement_in": displacement,
                "profile_type": profile_type,
                "measurement_m": measurements[i]
            })

# Create organized dataset
organized_data = pd.DataFrame(records)

# Save processed data
output_file = BASE_DIR / "data" / "processed_bending_data.csv"
organized_data.to_csv(output_file, index=False)

print("DATA PROCESSING COMPLETE")
print("------------------------")
print("Total measurements:", len(organized_data))
print("Locations:", locations.nunique())
print("Offsets:", organized_data["offset_in"].nunique())
print("Displacements:", organized_data["initial_displacement_in"].nunique())
print("\nProfile types:")
print(organized_data["profile_type"].value_counts())
print("\nSaved to:", output_file)

