import pandas as pd

"""
Analyze Marks Distribution  
"""

# Maximum Marks Student
def highest_marks(df):
    print("\n========== Highest Marks ==========")
    print(df['Total_Marks'].max())

# Lowest Marks
def lowest_marks(df):
    print("\n========== Lowest Marks ==========")
    print(df['Total_Marks'].min())
    
# Average Marks
def average_marks(df):
    print("\n========== Average Marks ==========")
    print(df['Total_Marks'].mean())
    
# Gender Wise Marks
def gender_marks(df):
    print("\n========== Gender Wise Marks ==========")
    print(df.groupby('Gender')['Total_Marks'].sum())

# Age Wise Marks
def age_marks(df):
    print("\n========== Age Wise Marks ==========")
    print(df.groupby('Age')['Total_Marks'].sum())

# City wise Marks
def city_marks(df):
    print("\n========== City wise Marks ==========")
    print(df.groupby('City')['Total_Marks'].sum())

# Study_hours wise Marks
def study_hours_marks(df):
    print("\n========== Study Hours Wise Marks ==========")
    print(df.groupby('Study_Hours')['Total_Marks'].sum())
    
# English Marks Wise Study_hours
def english_marks_study_hours(df):
    print("\n========== Study Hours Wise English Marks ==========")
    print(df.groupby('Study_Hours')['English_Marks'].sum())
    
# Mathematics_Marks Wise Study_hours
def math_marks_stdy_hours(df):
    print("\n========== Study Hours Wise Mathematical Marks ==========")
    print(df.groupby('Study_Hours')['Mathematics_Marks'].sum())
    
# Science_Marks Wise Study_hours
def science_marks_stdy_hours(df):
    print("\n========== Study Hours Wise Science Marks ==========")
    print(df.groupby('Study_Hours')['Science_Marks'].sum())
    
# Social Science_Marks Wise Study_hours
def social_science_marks_stdy_hours(df):
    print("\n========== Study Hours Wise Social Science Marks ==========")
    print(df.groupby('Study_Hours')['Social_Science_Marks'].sum())
    
# Computer Marks Wise Study_hours
def computer_marks_stdy_hours(df):
    print("\n========== Study Hours Wise Science Marks ==========")
    print(df.groupby('Study_Hours')['Computer_Marks'].sum())
    

"""
Attendace Analysis
"""
# Gender Wise Attendace
def gender_attendace(df):
    print("\n========== Gender Wise Attendace ==========")
    print(df.groupby('Gender')['Attendance'].sum())
    
# City Wise Attendace
def city_attendace(df):
    print("\n========== City Wise Attendace ==========")
    print(df.groupby('City')['Attendance'].sum())
    
# Age wise Attendace
def age_attendance(df):
    print("\n========== Age Wise Attendance ==========")
    print(df.groupby('Age')['Attendance'].sum())
    
# Percentage Wise Attendace 
def percentage_attendace(df):
    print("\n========== Percentage Wise Attendace ==========")
    print(df.groupby('Percentage')['Attendance'].sum())
    
# Science Marks wise Attendace
def scince_marks_attendance(df):
    print("\n========== Science Marks Wise Attendance")
    print(df.groupby('Science_Marks')['Attendance'].sum())

# Social Science Wise Attendance
def social_science_attendance(df):
    print("\n========== Social Science Wise Attendance ==========")
    print(df.groupby('Social_Science_Marks')['Attendance'].sum())
    
# Computer Marks wise attendance
def computer_wise_attendance(df):
    print("\n========== Computer Marks Wise Attendance ==========")
    print(df.groupby('Computer_Marks')['Attendance'].sum())
    

# Attendace wise marks

def attendace_marks(df):
    print("\n========== Attendance wise Marks ==========")
    print(df.groupby('Total_Marks')['Attendance'].sum())
    
    
"""
Study Hours Analysis
"""

# Study Hours Wise English Marks
def study_hours_english_marks(df):
    print("\n========== Study Hours Wise English Marks ==========")
    print(df.groupby('Study_Hours')['English_Marks'].sum())
    
# Study Hours Wise Mathematical Marks
def study_hours_math_marks(df):
    print("\n========== Study Hours Wise Mathematical Marks ==========")
    print(df.groupby('Study_Hours')['Mathematics_Marks'].sum())
    
# Study Hours Wise Science Marks
def study_hours_science_marks(df):
    print("\n========== Study Hours Wise Science Marks ==========")
    print(df.groupby('Study_Hours')['Science_Marks'].sum())
    
# Study Hours Wise Social Science Marks 
def study_hours_social_science_marks(df):
    print("\n========== Study Hours Wise English Marks ==========")
    print(df.groupby('Study_Hours')['Social_Science_Marks'].sum())
    
# Study Hours Wise Computer Marks
def study_hours_Computer_marks(df):
    print("\n========== Study Hours Wise Computer Marks ==========")
    print(df.groupby('Study_Hours')['Computer_Marks'].sum())
    
# Study Hours Wise Attendance
def study_hours_attendance(df):
    print("\n========== Study Hours wise Attendance ==========")
    print(df.groupby('Study_Hours')['Attendance'].sum())
    
# study Hours wise Total Marks
def study_hours_marks(df):
    print("\n========== Study Hours Wise Total Marks ==========")
    print(df.groupby('Study_Hours')['Total_Marks'].sum())
    
"""
Gender Wise Comparison
"""
# Gender With City
def gender_city(df):
    print("\n========== Gender Wise City ==========")
    print(df.groupby('Gender')['City'].count())
    
# Gender With English Marks
def gender_english_marks(df):
    print("\n========== Gender Wise English Marks ==========")
    print(df.groupby('Gender')['English_Marks'].sum())
    
# Gender Wise Science Marks
def gender_science_marks(df):
    print("\n========== Gender Wise Science Marks ==========")
    print(df.groupby('Gender')['Science_Marks'].sum())

# gender_wise_social_science_marks
def gender_wise_social_science_marks(df):
    print("\n========== Gender Wise Social Science Marks ==========")
    print(df.groupby('Gender')['Social_Science_Marks'].sum())
    
# Gender Wise Computer Marks
def gender_computer_marks(df):
    print("\n========== Gender Wise Computer Marks ==========")
    print(df.groupby('Gender')['Computer_Marks'].sum())
    
# Gender Wise Total Marks
def gender_wise_total_marks(df):
    print("\n========== Gender Wise Total Marks ==========")
    print(df.groupby('Gender')['Total_Marks'].sum()) 
    
# gender wise result
def gender_result(df):
    print("\n========== Gender Wise Result ==========")
    print(df.groupby('Gender')['Result'].count())
    
# gender wise age
def gender_age(df):
    print("\n ========== Gender Wise Age ==========")
    print(df.groupby('Gender')['Age'].sum())
    

    