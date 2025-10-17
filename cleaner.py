
import pandas as pd


def clean_data(df:pd.DataFrame):
    df=df.dropna()
    df=df.drop_duplicates()
    return df.reset_index(drop=True)

def save_cleaned_data(df:pd.DataFrame):
    df.to_csv('cleaned_data.csv', index=False)

    
def main():
    file_name=input("Enter the file name:")
    df=pd.read_csv(file_name)
    cleaned_df = clean_data(df)
    save_cleaned_data(cleaned_df)
    print("✅ Cleaning done! File saved as cleaned_data.csv")

if __name__ == "__main__":
    main()

   

      
        

    