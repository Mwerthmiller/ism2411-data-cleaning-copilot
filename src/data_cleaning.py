#import pandas
import pandas as pd 

#load sales_data_raw 
df = pd.read_csv("data/raw/sales_data_raw.csv")

#clean all the column names by removing any whitespace and also converitng all names to title case
#What: removes extra whitespace and also standarizes column names to title case
#Why: to make code easier to read and avoid any errors that may occur due to inconsistent column names
df.columns = df.columns.str.strip().str.title()

#clean price column by removing rows with invalid price values (negative or zero) or missing values
#What: dropping any rows with missing or invalid prices values
#Why: because these rows have data entry error and cannot be used for analysis
df = df.dropna(subset=["Price"])
df = df[df["Price"]>0]

#clean quantity column by removing rows with invalid price values (negative or zero) or missing values
#What: dropping any rows with missing or invalid quantity values
#Why: because these rows have data entry errors and cannot be used for analysis 
df = df.dropna(subset=["Quantity"])
df = df[df["Quantity"]>0]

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

 
    