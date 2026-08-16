from pathlib import Path
import re
import pandas as pd


# ============================================================
# PROJECT DIRECTORIES
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
CLEANED_DIR = DATA_DIR / "cleaned"

CLEANED_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# CLEAN COLUMN NAMES
# ============================================================

def clean_column_name(column):
    """
    Standardise Excel column names.

    Example:
        "Customer Name " -> "customer_name"
        "Payment\nDate"  -> "payment_date"
    """

    column = str(column)

    # Replace newlines/tabs with spaces
    column = re.sub(r"\s+", " ", column)

    # Remove leading/trailing spaces
    column = column.strip()

    # Convert to lowercase
    column = column.lower()

    # Replace spaces and special characters with underscores
    column = re.sub(r"[^a-z0-9]+", "_", column)

    # Remove leading/trailing underscores
    column = column.strip("_")

    return column


# ============================================================
# CLEAN TEXT VALUES
# ============================================================

def clean_text_columns(df):
    """
    Remove unnecessary whitespace from text columns.
    """

    for column in df.select_dtypes(include=["object"]).columns:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

        # Convert empty strings to missing values
        df[column] = df[column].replace(
            {
                "": pd.NA,
                "nan": pd.NA,
                "None": pd.NA,
                "null": pd.NA
            }
        )

    return df


# ============================================================
# CLEAN DATE COLUMNS
# ============================================================

def clean_date_columns(df):
    """
    Detect columns that appear to contain dates and convert them
    to proper datetime values.

    We only attempt conversion when the column name suggests
    that it contains a date.
    """

    date_keywords = [
        "date",
        "datetime",
        "time",
        "created",
        "updated",
        "transaction"
    ]

    for column in df.columns:

        column_lower = column.lower()

        if any(keyword in column_lower for keyword in date_keywords):

            converted = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            # Only replace the original column if conversion
            # produced at least some valid dates.
            if converted.notna().sum() > 0:
                df[column] = converted

    return df


# ============================================================
# REMOVE DUPLICATES
# ============================================================

def remove_duplicates(df):
    """
    Remove completely duplicated records.
    """

    before = len(df)

    df = df.drop_duplicates()

    after = len(df)

    return df, before - after


# ============================================================
# ADD FINANCIAL YEAR INFORMATION
# ============================================================

def add_financial_fields(df):
    """
    Add ClearVue financial reporting fields where a suitable
    date column exists.

    ClearVue's financial month:
      - starts on the last Saturday of the preceding month
      - ends on the last Friday of the current month

    This function currently identifies date columns but does
    NOT assume that every dataset should receive financial
    fields.

    The exact financial calendar will be validated against
    the actual transaction data before the final implementation.
    """

    date_column = None

    # Look for likely transaction/date columns
    preferred_names = [
        "transaction_date",
        "payment_date",
        "sales_date",
        "sale_date",
        "invoice_date",
        "order_date",
        "date"
    ]

    for name in preferred_names:

        if name in df.columns:
            date_column = name
            break

    # If no obvious date column exists, don't add anything.
    if date_column is None:
        return df

    if not pd.api.types.is_datetime64_any_dtype(df[date_column]):
        return df

    dates = df[date_column]

    # Calendar year/month are useful regardless of the
    # ClearVue financial calendar.
    df["calendar_year"] = dates.dt.year
    df["calendar_month"] = dates.dt.month

    return df


# ============================================================
# PROCESS ONE EXCEL FILE
# ============================================================

def process_file(file_path):

    print()
    print("=" * 70)
    print(f"Processing: {file_path.name}")
    print("=" * 70)

    try:

        # ----------------------------------------------------
        # READ EXCEL FILE
        # ----------------------------------------------------

        df = pd.read_excel(
            file_path,
            engine="openpyxl"
        )

        original_rows = len(df)
        original_columns = len(df.columns)

        print(f"Original rows:    {original_rows}")
        print(f"Original columns: {original_columns}")

        # ----------------------------------------------------
        # STANDARDISE COLUMN NAMES
        # ----------------------------------------------------

        df.columns = [
            clean_column_name(column)
            for column in df.columns
        ]

        # ----------------------------------------------------
        # REMOVE COMPLETELY EMPTY ROWS
        # ----------------------------------------------------

        df = df.dropna(how="all")

        # ----------------------------------------------------
        # REMOVE COMPLETELY EMPTY COLUMNS
        # ----------------------------------------------------

        df = df.dropna(axis=1, how="all")

        # ----------------------------------------------------
        # CLEAN TEXT
        # ----------------------------------------------------

        df = clean_text_columns(df)

        # ----------------------------------------------------
        # CLEAN DATES
        # ----------------------------------------------------

        df = clean_date_columns(df)

        # ----------------------------------------------------
        # REMOVE DUPLICATES
        # ----------------------------------------------------

        df, duplicates_removed = remove_duplicates(df)

        # ----------------------------------------------------
        # ADD FINANCIAL INFORMATION WHERE APPROPRIATE
        # ----------------------------------------------------

        df = add_financial_fields(df)

        # ----------------------------------------------------
        # RESET INDEX
        # ----------------------------------------------------

        df = df.reset_index(drop=True)

        # ----------------------------------------------------
        # OUTPUT FILE NAME
        # ----------------------------------------------------

        output_name = (
            file_path.stem
            + "_cleaned.xlsx"
        )

        output_path = CLEANED_DIR / output_name

        # ----------------------------------------------------
        # SAVE CLEANED DATA
        # ----------------------------------------------------

        df.to_excel(
            output_path,
            index=False,
            engine="openpyxl"
        )

        print(f"Cleaned rows:     {len(df)}")
        print(f"Cleaned columns:  {len(df.columns)}")
        print(f"Duplicates removed: {duplicates_removed}")
        print(f"Saved to: {output_path}")

        return {
            "file": file_path.name,
            "original_rows": original_rows,
            "cleaned_rows": len(df),
            "columns": len(df.columns),
            "duplicates_removed": duplicates_removed,
            "status": "SUCCESS"
        }

    except Exception as e:

        print(f"ERROR processing {file_path.name}")
        print(e)

        return {
            "file": file_path.name,
            "original_rows": None,
            "cleaned_rows": None,
            "columns": None,
            "duplicates_removed": None,
            "status": f"ERROR: {e}"
        }


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():

    print()
    print("=" * 70)
    print("CLEARVUE DATA CLEANING PIPELINE")
    print("=" * 70)

    # Find all Excel files in data/
    excel_files = list(DATA_DIR.glob("*.xlsx"))

    # Don't accidentally process files that were already cleaned
    excel_files = [
        file for file in excel_files
        if "_cleaned" not in file.stem.lower()
    ]

    if not excel_files:

        print()
        print("No Excel files found in:")
        print(DATA_DIR)
        print()
        return

    print()
    print(f"Found {len(excel_files)} Excel files.")
    print()

    results = []

    # --------------------------------------------------------
    # PROCESS EVERY FILE
    # --------------------------------------------------------

    for file_path in sorted(excel_files):

        result = process_file(file_path)

        results.append(result)

    # --------------------------------------------------------
    # CREATE SUMMARY
    # --------------------------------------------------------

    summary = pd.DataFrame(results)

    summary_path = CLEANED_DIR / "cleaning_summary.xlsx"

    summary.to_excel(
        summary_path,
        index=False,
        engine="openpyxl"
    )

    # --------------------------------------------------------
    # FINAL OUTPUT
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("CLEANING COMPLETE")
    print("=" * 70)

    print(f"Files processed: {len(excel_files)}")
    print(f"Output folder:   {CLEANED_DIR}")
    print(f"Summary file:    {summary_path}")

    print()
    print(summary.to_string(index=False))


# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":
    main()