#import pandas
import pandas as pd 

#load sales_data_raw 
df = pd.read_csv("data/raw/sales_data_raw.csv")

#Copilot Code

#this should clean all names in column by removing whitespace and also converting all names to a standarized format
def clean_column_names(df):
    df.columns = df.columns.str.strip().str.title()
    return df

#copilot did not use clean_column_names function so I will apply it here
df = clean_column_names(df)

#this should remove all rows with invalid price or quantity values as they are not able to be used for analysis
def remove_invalid_rows(df):
    df = df.dropna(subset=["Price", "Quantity"])
    df = df[(df["Price"]>0) & (df["Quantity"]>0)]
    return df

#again copilot did not use remove_invalid_rows function so I will apply it here
df = remove_invalid_rows(df)

#run and test script
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())

 
    