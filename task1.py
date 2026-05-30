import pandas as pd

def clean_netflix_data(input_file, output_file):
    # Load the dataset
    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)

    # Clean missing data by filling nulls in 'director' and 'cast' with 'unknown'
    print("Cleaning missing data in 'director' and 'cast'...")
    df['director'] = df['director'].fillna('unknown')
    df['cast'] = df['cast'].fillna('unknown')

    # Drop duplicate rows
    print("Dropping duplicate rows...")
    df = df.drop_duplicates()

    # Standardize column names to lowercase with underscores
    print("Standardizing column names...")
    df.columns = [col.lower().strip().replace(' ', '_') for col in df.columns]

    # Convert 'date_added' to datetime format
    print("Converting 'date_added' to datetime...")
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    # Standardize all text columns to lowercase and remove leading/trailing spaces
    # This is done AFTER date conversion to ensure the original string is parsed correctly
    print("Standardizing text columns...")
    text_columns = df.select_dtypes(include=['object']).columns
    for col in text_columns:
        df[col] = df[col].astype(str).str.lower().str.strip()

    # Apply date format (dd-mm-yyyy) as a string before saving
    # This ensures the CSV shows the exact format requested
    print("Formatting 'date_added' as dd-mm-yyyy...")
    df['date_added'] = df['date_added'].dt.strftime('%d-%m-%Y')

    # Save the output
    print(f"Saving cleaned data to {output_file}...")
    df.to_csv(output_file, index=False)
    print("Processing complete.")

if __name__ == "__main__":
    clean_netflix_data('netflix_titles.csv', 'cleaned_netflix_titles.csv')
