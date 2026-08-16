import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from pymongo import MongoClient


# ============================================================
# PROJECT PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data" / "cleaned"


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv(BASE_DIR / ".env")

MONGO_URI = os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError(
        "MONGO_URI was not found. "
        "Make sure your .env file contains MONGO_URI."
    )


# ============================================================
# MONGODB CONFIGURATION
# ============================================================

DATABASE_NAME = "ClearVue"


# ============================================================
# FILE → COLLECTION MAPPING
# ============================================================

FILES_TO_IMPORT = {

    "Customer_cleaned.xlsx":
        "customers",

    "Customer Categories_cleaned.xlsx":
        "customer_categories",

    "Customer Regions_cleaned.xlsx":
        "customer_regions",

    "Customer Account Parameters_cleaned.xlsx":
        "customer_parameters",

    "Representatives_cleaned.xlsx":
        "representatives",

    "Products_cleaned.xlsx":
        "products",

    "Products Styles_cleaned.xlsx":
        "product_styles",

    "Product Categories_cleaned.xlsx":
        "product_categories",

    "Product Brands_cleaned.xlsx":
        "product_brands",

    "Product Ranges_cleaned.xlsx":
        "product_ranges",

    "Trans Types_cleaned.xlsx":
        "transaction_types",

    "Suppliers_cleaned.xlsx":
        "suppliers",

    "Purchases Headers_cleaned.xlsx":
        "purchase_headers",

    "Purchases Lines_cleaned.xlsx":
        "purchase_lines",

    "Sales Header_cleaned.xlsx":
        "sales_headers",

    "Payment Header_cleaned.xlsx":
        "payment_headers",

    # IMPORTANT:
    # Payment Lines are NOT imported here.
    #
    # They are already being streamed through:
    #
    # Excel → Kafka → MongoDB
    #
    # Therefore we don't want to duplicate them.


}


# ============================================================
# CONNECT TO MONGODB
# ============================================================

print()
print("=" * 70)
print("CLEARVUE EXCEL → MONGODB IMPORT")
print("=" * 70)
print()

print("Connecting to MongoDB...")

mongo_client = MongoClient(MONGO_URI)

# Test connection
mongo_client.admin.command("ping")

print("Connected to MongoDB.")
print()


database = mongo_client[DATABASE_NAME]


# ============================================================
# IMPORT FUNCTION
# ============================================================

def import_excel_to_mongodb(file_name, collection_name):

    file_path = DATA_DIR / file_name

    print("-" * 70)
    print(f"File:       {file_name}")
    print(f"Collection: {collection_name}")
    print("-" * 70)

    # --------------------------------------------------------
    # Check that the file exists
    # --------------------------------------------------------

    if not file_path.exists():

        print("ERROR: File not found.")
        print(f"Expected location: {file_path}")
        print()

        return 0


    # --------------------------------------------------------
    # Read Excel file
    # --------------------------------------------------------

    try:

        df = pd.read_excel(
            file_path,
            engine="openpyxl"
        )

    except Exception as e:

        print(f"ERROR reading Excel file: {e}")
        print()

        return 0


    print(f"Rows found: {len(df)}")


    # --------------------------------------------------------
    # Replace NaN with None
    # --------------------------------------------------------

    df = df.where(
        pd.notnull(df),
        None
    )


    # --------------------------------------------------------
    # Convert DataFrame to MongoDB documents
    # --------------------------------------------------------

    documents = df.to_dict(
        orient="records"
    )


    if not documents:

        print("No records to import.")
        print()

        return 0


    # --------------------------------------------------------
    # Select MongoDB collection
    # --------------------------------------------------------

    collection = database[collection_name]


    # --------------------------------------------------------
    # IMPORTANT:
    # Avoid accidentally duplicating data.
    #
    # For this first import, we clear the collection before
    # loading the cleaned dataset.
    # --------------------------------------------------------

    existing_count = collection.count_documents({})

    if existing_count > 0:

        print(
            f"Collection already contains "
            f"{existing_count} documents."
        )

        answer = input(
            "Replace existing collection? (y/n): "
        )

        if answer.lower() != "y":

            print("Skipped.")
            print()

            return 0

        collection.delete_many({})

        print("Existing documents removed.")


    # --------------------------------------------------------
    # Insert documents
    # --------------------------------------------------------

    result = collection.insert_many(
        documents
    )


    inserted_count = len(
        result.inserted_ids
    )


    print(
        f"✓ Successfully inserted "
        f"{inserted_count} documents."
    )

    print()

    return inserted_count


# ============================================================
# IMPORT ALL DATASETS
# ============================================================

total_imported = 0

successful_files = 0


try:

    for file_name, collection_name in FILES_TO_IMPORT.items():

        count = import_excel_to_mongodb(
            file_name,
            collection_name
        )

        if count > 0:

            total_imported += count

            successful_files += 1


    # ========================================================
    # FINAL SUMMARY
    # ========================================================

    print()
    print("=" * 70)
    print("IMPORT COMPLETE")
    print("=" * 70)

    print(
        f"Files imported:       {successful_files}"
    )

    print(
        f"Total documents:      {total_imported}"
    )

    print(
        f"MongoDB database:     {DATABASE_NAME}"
    )

    print("=" * 70)
    print()


except KeyboardInterrupt:

    print()
    print("Import stopped by user.")


finally:

    mongo_client.close()

    print("MongoDB connection closed.")
