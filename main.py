import pandas as pd 
import numpy as np
from sklearn.impute import SimpleImputer
import time

class DataProcessor:
    def __init__(self):
        self.file = None
        self.data_range1 = None
        self.data_range2 = None
        self.imputer = SimpleImputer(missing_values=np.nan, strategy='mean')

    def set_data_ranges(self):
        self.data_range1 = input('Enter the range for features (Matrix/0:3//1:2/:-1): ')
        self.data_range2 = input('Enter the range for target variable (vector/-2/-1/-3): ')

    def parse_slice(self, slice_str):
        if ':' in slice_str:
            parts = slice_str.split(':')
            start = int(parts[0]) if parts[0] else 0
            stop = int(parts[1]) if parts[1] else None
            return slice(start, stop)
        return int(slice_str)

    def load_data(self, file):
        self.file = file
        self.dataset = pd.read_csv(file)
    
        # Logic from your original code
        idx_x = self.parse_slice(self.data_range1)
        idx_y = self.parse_slice(self.data_range2)

        self.X = self.dataset.iloc[:, idx_x].values
        self.y = self.dataset.iloc[:, idx_y].values

    def save_result(self, output_file="cleaned_result.csv"):
        # Changing the result to a DataFrame for better CSV output
        df_hasil = pd.DataFrame(self.X)
        df_hasil.to_csv(output_file, index=False)
        print(f"File successfully saved as: {output_file}")

    def handle_missing_data(self):
        print("Handling missing data...")
        df_temp = pd.DataFrame(self.X)

        for col in df_temp.columns:
            df_temp[col] = df_temp[col].astype(str).str.replace('"', '').str.replace(',', '').str.strip()

            # change to numeric, non-convertible values will become NaN
            df_temp[col] = pd.to_numeric(df_temp[col], errors='coerce')

        self.X = df_temp.values
        self.X = self.imputer.fit_transform(self.X)
        df_result = pd.DataFrame(self.X).round(2) # Round to 2 decimal places for cleaner output
        print("Missing data handled successfully.")

    def print_data(self):
        # Added this method so the call in the main loop works
        print("\n--- Processed Data Result (X) ---")
        print(self.X)


# Main program
print('Data processing python running...')

# Starting
actions = ""

while actions != 'off':
    print("\n" + "="*40)
    actions = input('Enter the actions to perform (data/off/tutorial): ').lower()
    
    if actions == 'data':
        processor = DataProcessor()
        processor.set_data_ranges()
        file_path = input('Enter path to dataset (csv): ')
        
        # Try-except block to handle potential errors
        try:
            processor.load_data(file_path)
            processor.handle_missing_data()
            
            # Shows the result after handling missing data
            processor.print_data()
            
            save = input("\nSave to CSV file as well? (y/n): ")
            if save.lower() == 'y':
                pd.DataFrame(processor.X).to_csv("copy_result.csv", index=False)
                print("File successfully saved as: copy_result.csv")

        except Exception as e:
            print(f"\n[ERROR]: {e}")
            print("Make sure the file exists and the selected column ranges are correct.")

    elif actions == 'tutorial':
        print("\n" + "-"*15 + " QUICK TUTORIAL " + "-"*15)
        time.sleep(1)
        print("1. X (Features): Input columns. Example '0:3' for columns 0, 1, and 2.")
        time.sleep(1)
        print("2. y (Target): The column you want to predict. Example '-1' for the last column.")
        time.sleep(1)
        print("3. The program automatically fills missing values using the column average (Mean).")
        time.sleep(1)
        print("4. IMPORTANT: Ensure the CSV file is closed in Excel before running the process.")
        time.sleep(1)
        print("-" * 46)

    elif actions == 'off':
        print('Program terminated. See you again!')
    
    else:
        print("Unknown command. Please choose: data, off, or tutorial.")