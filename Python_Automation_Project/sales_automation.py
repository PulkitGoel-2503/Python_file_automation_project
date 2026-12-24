import pandas as pd
from pathlib import Path


# STEP 1: Define folder paths

BASE_DIR = Path(__file__).parent

INPUT_FOLDER = BASE_DIR / "Input"
OUTPUT_FOLDER = BASE_DIR / "Output"

OUTPUT_FOLDER.mkdir(exist_ok=True)

TRACKING_FILE = BASE_DIR / "processed_files.txt"


# STEP 2: Load previously processed file records

processed_files = {}

if TRACKING_FILE.exists():

    with open(TRACKING_FILE, "r") as f:

        for line in f:

            parts = line.strip().rsplit(",", 1)

            # Read only records containing filename and timestamp
            if len(parts) == 2:

                filename, modified_time = parts

                try:
                    processed_files[filename] = float(modified_time)

                except ValueError:
                    continue


# STEP 3: Process CSV files

for file in sorted(INPUT_FOLDER.glob("*.csv")):

    current_modified_time = file.stat().st_mtime

    # Check whether file was processed earlier

    if file.name in processed_files:

        if processed_files[file.name] == current_modified_time:

            print("Already processed. Skipping:", file.name)

            continue

        else:

            print("File updated. Processing again:", file.name)

    else:

        print("New file found:", file.name)


    # STEP 4: Read CSV file

    print("\nProcessing:", file.name)

    df = pd.read_csv(file)

    print("Original rows:", len(df))


    # STEP 5: Check data quality

    duplicates = df.duplicated().sum()

    missing_values = df.isnull().sum().sum()

    print("Duplicate Records:", duplicates)

    print("Missing Values:", missing_values)


    # STEP 6: Clean data

    df = df.drop_duplicates()

    df["Quantity"] = df["Quantity"].fillna(
        df["Quantity"].median()
    )

    df["Price"] = df["Price"].fillna(
        df["Price"].median()
    )

    df["Region"] = df["Region"].fillna(
        df["Region"].mode()[0]
    )

    df["Order_Date"] = df["Order_Date"].fillna(
        df["Order_Date"].mode()[0]
    )

    df["Category"] = df["Category"].fillna(
        df["Category"].mode()[0]
    )

    df["Product"] = df["Product"].fillna(
        df["Product"].mode()[0]
    )


    # STEP 7: Create Total Sales column

    df["Total_Sales"] = df["Quantity"] * df["Price"]


    # STEP 8: Save cleaned CSV file

    OUTPUT_FILE = OUTPUT_FOLDER / f"{file.stem}_cleaned.csv"

    df.to_csv(OUTPUT_FILE, index=False)


    # STEP 9: Update tracking record

    processed_files[file.name] = current_modified_time

    with open(TRACKING_FILE, "w") as f:

        for filename, modified_time in processed_files.items():

            f.write(f"{filename},{modified_time}\n")


    # STEP 10: Print processing report

    print("Final rows:", len(df))

    print(
        "Remaining missing values:",
        df.isnull().sum().sum()
    )

    print("Report saved at:", OUTPUT_FILE)


print("\nAll files checked successfully!")