"""
Dataset Cleaner
===============

This script cleans messy CSV files by:
- Removing duplicate rows
- Handling missing values intelligently
- Normalizing numeric columns
- Cleaning column names and values
- Converting column names to snake_case

How to Run:
-----------
python dataset_cleaner.py <path_to_csv_file>

Example:
--------
python dataset_cleaner.py data.csv
# Output: data_cleaned.csv
"""

import pandas as pd
import sys
import os
import re


def to_snake_case(name):
    """
    Convert a string to snake_case.
    
    Args:
        name (str): The string to convert
        
    Returns:
        str: The string in snake_case format
    """
    # Insert underscore before uppercase letters (except first character)
    name = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    # Insert underscore before uppercase letters that follow lowercase
    name = re.sub('([a-z0-9])([A-Z])', r'\1_\2', name)
    # Replace spaces and special characters with underscores
    name = re.sub(r'[^a-zA-Z0-9]+', '_', name)
    # Convert to lowercase
    name = name.lower()
    # Remove leading/trailing underscores
    name = name.strip('_')
    return name


def clean_dataset(input_path):
    """
    Clean a CSV dataset according to specified rules.
    
    Args:
        input_path (str): Path to the input CSV file
        
    Returns:
        pd.DataFrame: The cleaned dataframe
    """
    # Step 1: Load the CSV file
    print(f"Loading CSV file: {input_path}")
    try:
        df = pd.read_csv(input_path)
    except FileNotFoundError:
        print(f"Error: File '{input_path}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading CSV file: {e}")
        sys.exit(1)
    
    original_row_count = len(df)
    print(f"Original row count: {original_row_count}")
    print(f"Original column count: {len(df.columns)}")
    
    # Step 2: Strip whitespace from column names
    print("\nStep 1: Cleaning column names...")
    df.columns = df.columns.str.strip()
    
    # Step 3: Convert column names to snake_case
    print("Step 2: Converting column names to snake_case...")
    df.columns = [to_snake_case(col) for col in df.columns]
    
    # Step 4: Strip whitespace from all string values
    print("Step 3: Stripping whitespace from values...")
    for col in df.columns:
        if df[col].dtype == 'object':  # String/object columns
            df[col] = df[col].astype(str).str.strip()
            # Replace 'nan' strings (from conversion) back to NaN
            df[col] = df[col].replace('nan', pd.NA)
    
    # Step 5: Remove duplicate rows
    print("Step 4: Removing duplicate rows...")
    duplicates_before = len(df)
    df = df.drop_duplicates()
    duplicates_removed = duplicates_before - len(df)
    print(f"  Removed {duplicates_removed} duplicate row(s)")
    
    # Step 6: Handle missing values
    print("\nStep 5: Handling missing values...")
    
    # Drop rows where more than 50% of values are null
    threshold = len(df.columns) * 0.5
    rows_before_drop = len(df)
    df = df.dropna(thresh=threshold)
    rows_dropped = rows_before_drop - len(df)
    print(f"  Dropped {rows_dropped} row(s) with >50% null values")
    
    # Identify numeric and categorical columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
    
    print(f"  Found {len(numeric_cols)} numeric column(s)")
    print(f"  Found {len(categorical_cols)} categorical column(s)")
    
    # Fill numeric columns with mean
    for col in numeric_cols:
        null_count = df[col].isna().sum()
        if null_count > 0:
            mean_value = df[col].mean()
            df[col].fillna(mean_value, inplace=True)
            print(f"  Filled {null_count} null value(s) in '{col}' with mean: {mean_value:.2f}")
    
    # Fill categorical columns with mode
    for col in categorical_cols:
        null_count = df[col].isna().sum()
        if null_count > 0:
            mode_value = df[col].mode()
            if len(mode_value) > 0:
                df[col].fillna(mode_value[0], inplace=True)
                print(f"  Filled {null_count} null value(s) in '{col}' with mode: '{mode_value[0]}'")
            else:
                # If no mode exists (all values are unique), fill with 'unknown'
                df[col].fillna('unknown', inplace=True)
                print(f"  Filled {null_count} null value(s) in '{col}' with 'unknown'")
    
    # Step 7: Normalize numeric columns using min-max normalization
    print("\nStep 6: Normalizing numeric columns...")
    normalized_count = 0
    for col in numeric_cols:
        col_min = df[col].min()
        col_max = df[col].max()
        # Only normalize if there's variation (max != min)
        if col_max != col_min:
            df[col] = (df[col] - col_min) / (col_max - col_min)
            normalized_count += 1
            print(f"  Normalized '{col}' (range: {col_min:.2f} to {col_max:.2f})")
        else:
            print(f"  Skipped '{col}' (constant value: {col_min:.2f})")
    
    cleaned_row_count = len(df)
    
    # Step 8: Generate output filename
    base_name = os.path.splitext(input_path)[0]
    output_path = f"{base_name}_cleaned.csv"
    
    # Step 9: Save cleaned CSV
    print(f"\nSaving cleaned dataset to: {output_path}")
    df.to_csv(output_path, index=False)
    
    # Step 10: Print summary
    print("\n" + "="*50)
    print("CLEANING SUMMARY")
    print("="*50)
    print(f"Original row count:        {original_row_count}")
    print(f"Cleaned row count:         {cleaned_row_count}")
    print(f"Rows removed:              {original_row_count - cleaned_row_count}")
    print(f"Number of columns normalized: {normalized_count}")
    print(f"Output file:               {output_path}")
    print("="*50)
    
    return df


def main():
    """
    Main function to handle command line arguments and execute cleaning.
    """
    # Check if input file path is provided
    if len(sys.argv) < 2:
        print("Error: Please provide the path to a CSV file.")
        print("\nUsage: python dataset_cleaner.py <path_to_csv_file>")
        print("Example: python dataset_cleaner.py data.csv")
        sys.exit(1)
    
    input_path = sys.argv[1]
    
    # Check if file exists
    if not os.path.exists(input_path):
        print(f"Error: File '{input_path}' does not exist.")
        sys.exit(1)
    
    # Check if file is a CSV
    if not input_path.lower().endswith('.csv'):
        print(f"Warning: File '{input_path}' does not have a .csv extension.")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            print("Aborted.")
            sys.exit(1)
    
    # Clean the dataset
    clean_dataset(input_path)


if __name__ == "__main__":
    main()

