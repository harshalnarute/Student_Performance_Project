import pandas as pd

# Data Explore

def dataset_info(df):
    
    print("\n========== First 5 Rows ==========")
    print(df.head())
    
    print("\n========== Last 5 Rows ==========")
    print(df.tail())
    
    print("\n========== Dataset Shape ==========")
    print(df.shape)
    
    print("\n========== Dataset Data Types ==========")
    print(df.dtypes)
    
    print("\n========== Dataset Description ==========")
    print(df.describe())
    
    print("\n========== Dataset Information ==========")
    print(df.info())
    
    print("\n========== Dataset Column Names ==========")
    print(df.columns)
    
    print("\n========== Top 10 Students ==========")
    print(df.sort_values(by="Total_Marks", ascending=False)[["Student_Name", "Total_Marks"]].head(10))
    
# Find Missing Values

def missing_values(df):
    print("\n========== Missing Values ==========")
    print(df.isnull().sum())
    
# Fill Null Values
def fill_null_values(df):
    print("\n========== Fill Null Values ==========")
    print(df['Attendance'].fillna(0))
    print(df['Study_Hours'].fillna(0))
    print(df['Parental_Education'].fillna('NA'))
    
# Find Duplicate Values

def chech_duplicate(df):
    print("\n========== Duplicate values ==========")
    print(df.duplicated().sum())
    
def remove_duplicate(df):
    print("\n========== Remove Duplicates ==========")
    df = df.drop_duplicates()
    return df

# Save New Clear Dataset

def new_dataset(df):
    df.to_csv("data/student_performace_data_clear.csv",index = False)
    print("New Clear Dataset Clear Successfully...")
    
    