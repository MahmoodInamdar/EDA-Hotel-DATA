import pandas as pd
import numpy as np
import re

def load_data(file_path):
    """
    Load hotel data from CSV file
    
    Args:
        file_path (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded hotel data
    """
    try:
        df = pd.read_csv(file_path)
        print(f"Data loaded successfully. Shape: {df.shape}")
        return df
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def check_data_quality(df):
    """
    Check data quality and print summary statistics
    
    Args:
        df (pd.DataFrame): Hotel data dataframe
    """
    print("\n=== DATA QUALITY CHECK ===")
    print(f"Total rows: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nData types:")
    print(df.dtypes)
    print("\nDuplicate rows:", df.duplicated().sum())

def clean_data(df):
    """
    Clean the hotel data by handling missing values, duplicates, and inconsistencies
    
    Args:
        df (pd.DataFrame): Raw hotel data
        
    Returns:
        pd.DataFrame: Cleaned hotel data
    """
    print("\n=== CLEANING DATA ===")
    
    # Create a copy to avoid modifying original data
    df_clean = df.copy()
    
    # Remove duplicates
    initial_rows = len(df_clean)
    df_clean = df_clean.drop_duplicates()
    if len(df_clean) < initial_rows:
        print(f"Removed {initial_rows - len(df_clean)} duplicate rows")
    
    # Handle missing values
    # For numeric columns, fill with median
    numeric_columns = ['Price per Night', 'Rating', 'Number of Reviews']
    for col in numeric_columns:
        if df_clean[col].isnull().sum() > 0:
            median_val = df_clean[col].median()
            df_clean[col].fillna(median_val, inplace=True)
            print(f"Filled missing values in {col} with median: {median_val:.2f}")
    
    # For categorical columns, fill with mode
    categorical_columns = ['City', 'Room Type', 'Amenities']
    for col in categorical_columns:
        if df_clean[col].isnull().sum() > 0:
            mode_val = df_clean[col].mode()[0]
            df_clean[col].fillna(mode_val, inplace=True)
            print(f"Filled missing values in {col} with mode: {mode_val}")
    
    # For boolean column, fill with False (assuming unavailable if missing)
    if df_clean['Is Available'].isnull().sum() > 0:
        df_clean['Is Available'].fillna(False, inplace=True)
        print("Filled missing values in Is Available with False")
    
    # Standardize room types
    df_clean['Room Type'] = df_clean['Room Type'].str.strip().str.title()
    
    # Clean amenities - remove extra spaces and standardize
    df_clean['Amenities'] = df_clean['Amenities'].apply(lambda x: 
        ', '.join([amenity.strip() for amenity in str(x).split(',')]))
    
    # Ensure price is positive
    df_clean = df_clean[df_clean['Price per Night'] > 0]
    
    # Ensure rating is between 0 and 5
    df_clean = df_clean[(df_clean['Rating'] >= 0) & (df_clean['Rating'] <= 5)]
    
    # Ensure number of reviews is non-negative
    df_clean = df_clean[df_clean['Number of Reviews'] >= 0]
    
    print(f"Data cleaning completed. Final shape: {df_clean.shape}")
    return df_clean

def normalize_amenities(df):
    """
    Normalize amenities by creating binary columns for each amenity type
    
    Args:
        df (pd.DataFrame): Hotel data with amenities column
        
    Returns:
        pd.DataFrame: Data with normalized amenity columns
    """
    print("\n=== NORMALIZING AMENITIES ===")
    
    # Get all unique amenities
    all_amenities = set()
    for amenities in df['Amenities']:
        if pd.notna(amenities):
            amenity_list = [amenity.strip() for amenity in str(amenities).split(',')]
            all_amenities.update(amenity_list)
    
    # Create binary columns for each amenity
    for amenity in sorted(all_amenities):
        df[f'Amenity_{amenity.replace(" ", "_")}'] = df['Amenities'].apply(
            lambda x: 1 if pd.notna(x) and amenity in str(x) else 0
        )
    
    print(f"Created {len(all_amenities)} amenity columns")
    return df

def get_cleaning_summary(df_original, df_cleaned):
    """
    Generate a summary of the cleaning process
    
    Args:
        df_original (pd.DataFrame): Original data
        df_cleaned (pd.DataFrame): Cleaned data
    """
    print("\n=== CLEANING SUMMARY ===")
    print(f"Original data shape: {df_original.shape}")
    print(f"Cleaned data shape: {df_cleaned.shape}")
    print(f"Rows removed: {len(df_original) - len(df_cleaned)}")
    print(f"Data retention: {len(df_cleaned)/len(df_original)*100:.1f}%")
    
    # Check for any remaining missing values
    remaining_missing = df_cleaned.isnull().sum().sum()
    if remaining_missing == 0:
        print("✓ No missing values remaining")
    else:
        print(f"⚠ {remaining_missing} missing values still present")
