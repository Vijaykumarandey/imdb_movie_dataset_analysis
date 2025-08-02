import pandas as pd
filepath = r"C:\Users\andey\Downloads\movie_metadata.csv\movie_metadata.csv"

def read_dataset(file_path):
    
    try:
        df = pd.read_csv(file_path)
        print(f"File {file_path} loaded successfully.")
        return df
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return None
    except Exception as e:
        print(f"Error while reading file: {e}")
        return None
    
df = read_dataset(filepath)
print(df.shape)
