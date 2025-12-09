#import pandas
import pandas as pd 

#Copilot Code

#this should clean all names in column by removing whitespace and also converting all names to a standarized format

def clean_column_names(df):
    df.columns = df.columns.str.strip().str.lower()
    return df

#Copilot orginally used title case but I change it to lower case so that people would not run into errors if they used wrong capitalization

#this should remove all rows with invalid price or quantity values as they are not able to be used for analysis

def remove_invalid_rows(df):
    df = df[(df["price"]>0) & (df["qty"]>0)]
    return df

#I removed extra section df.dropna(subset=["Price", "qty"])) since it will be used in handle_missing_values

#this should handle missing values by dropping rows with missing information

def handle_missing_values(df):
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
    df = df.dropna(subset=["price", "qty"])
    return df

#changed df.dropna to df.dropna(subset=["price", "qty"])

#this function will load the data

def load_data(file_path):
    df = pd.read_csv(file_path)
    return df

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
 
    