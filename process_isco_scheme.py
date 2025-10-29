import pandas as pd

def process_excel_to_csv(input_file: str, output_file: str):
    # Read the Excel file and force 'ISCO 08 Code' to be read as string
    df = pd.read_excel(
        input_file,
        sheet_name='ISCO-08 EN Struct and defin',
        engine='openpyxl',
        dtype={'ISCO 08 Code': str}
    )

    # Filter rows where 'ISCO 08 Code' has at least 4 characters
    df = df[df['ISCO 08 Code'].str.len() >= 4]

    # Fill NaNs with empty strings to avoid errors during concatenation
    df.fillna('', inplace=True)

    # Concatenate the specified columns into a single 'text' column
    df['text'] = df['Title EN'] + ' ' + df['Definition'] + ' ' + df['Tasks include'] + ' ' + df['Included occupations']

    # Create a new DataFrame with the required columns
    result_df = df[['ISCO 08 Code', 'Title EN', 'text']].rename(columns={
        'ISCO 08 Code': 'id',
        'Title EN': 'title'
    })

    # Save the result to a CSV file
    result_df.to_csv(output_file, index=False)
    print(f"Processed data saved to {output_file}")

# Example usage
process_excel_to_csv('ISCO-08 scheme.xlsx', 'processed_data.csv')