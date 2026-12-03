import pandas as pd
import numpy as np
from pathlib import Path


def load_data(file_path):
    """
    Load the raw e-commerce transaction dataset.
    """
    df = pd.read_csv(file_path)

    print("Dataset loaded successfully!")
    print("Original shape:", df.shape)

    return df

#Add duplicate removal function

def remove_duplicates(df):
    """
    Remove duplicate transactions using transaction_id.
    """
    before = len(df)

    df = df.drop_duplicates(
        subset=['transaction_id'],
        keep='first'
    )

    after = len(df)

    print("Duplicate records removed:", before - after)
    print("Records after duplicate removal:", after)

    return df

#Add invalid-value flagging function

def flag_invalid_values(df):
    """
    Identify invalid financial values without deleting records.
    """

    df['invalid_discount_flag'] = ~df['discount_percent'].between(0, 100)

    df['invalid_shipping_flag'] = df['shipping_cost'] < 0

    df['invalid_refund_flag'] = df['refund_amount'] < 0

    df['invalid_gst_flag'] = df['gst_amount'] < 0

    print("Invalid-value flags created!")

    print("Invalid discounts:",
          df['invalid_discount_flag'].sum())

    print("Negative shipping costs:",
          df['invalid_shipping_flag'].sum())

    print("Negative refunds:",
          df['invalid_refund_flag'].sum())

    print("Negative GST:",
          df['invalid_gst_flag'].sum())

    return df


#Add date conversion and missing-value handling

def handle_dates(df):
    """
    Convert date columns into datetime format.
    """

    date_columns = [
        'transaction_date',
        'delivery_date',
        'return_date'
    ]

    for col in date_columns:
        df[col] = pd.to_datetime(
            df[col],
            errors='coerce'
        )

    print("Date conversion completed!")

    return df


def handle_missing_values(df):
    """
    Handle categorical missing values.
    Preserve meaningful missing values in other columns.
    """

    df['loyalty_member'] = (
        df['loyalty_member'].fillna('Unknown')
    )

    df['payment_mode'] = (
        df['payment_mode'].fillna('Unknown')
    )

    print("Missing categorical values handled!")

    return df

#Add feature-engineering function

def create_features(df):
    """
    Create transaction date and sales-related features.
    """

    # Date features
    df['transaction_year'] = df['transaction_date'].dt.year
    df['transaction_month'] = df['transaction_date'].dt.month
    df['transaction_month_name'] = df['transaction_date'].dt.month_name()
    df['transaction_quarter'] = df['transaction_date'].dt.quarter
    df['transaction_day'] = df['transaction_date'].dt.day
    df['transaction_weekday'] = df['transaction_date'].dt.day_name()

    # Sales features
    df['gross_sales'] = (
        df['product_price'] * df['quantity']
    )

    df['discount_amount'] = (
        df['product_price'] - df['final_price']
    )

    df['total_discount'] = (
        df['discount_amount'] * df['quantity']
    )

    df['net_revenue'] = (
        df['final_price'] * df['quantity']
    )

    print("Feature engineering completed!")

    return df

#Create the complete cleaning pipeline

def clean_data(file_path):
    """
    Execute the complete data cleaning pipeline.
    """

    # Step 1: Load raw data
    df = load_data(file_path)

    # Step 2: Remove duplicate transactions
    df = remove_duplicates(df)

    # Step 3: Flag invalid financial values
    df = flag_invalid_values(df)

    # Step 4: Convert date columns
    df = handle_dates(df)

    # Step 5: Handle missing values
    df = handle_missing_values(df)

    # Step 6: Create new features
    df = create_features(df)

    print("\nData cleaning pipeline completed!")
    print("Final dataset shape:", df.shape)

    return df

# Add CSV export function

def save_cleaned_data(df, output_path):
    """
    Export the cleaned dataset to CSV.
    """

    df.to_csv(
        output_path,
        index=False
    )

    print("Cleaned dataset exported successfully!")
    print("Saved at:", output_path)


# Main execution block

if __name__ == "__main__":

    BASE_DIR = Path(__file__).resolve().parent.parent

    input_path = BASE_DIR / "data" / "ecommerce-transactions-raw.csv"

    output_path = BASE_DIR / "data" / "ecommerce-transactions-cleaned.csv"

    cleaned_df = clean_data(input_path)

    save_cleaned_data(cleaned_df, output_path)