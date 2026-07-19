# import modules

import os
from src.load_data import load_data
from src.preprocessing import *
from src.analysis import *
from src.visualization import *
from src.report import generate_report

# Create the required folder

os.makedirs("images",exist_ok=True)
os.makedirs("reports",exist_ok=True)

# Load dataset

print('\n'+ "=" * 60)
print("Loading Dataset")
print("=" * 60)
df = load_data('data/Student_performace_dataset.csv')

# Data Preprocessing

dataset_info(df)

missing_values(df)
 
chech_duplicate(df)

remove_duplicate(df)

new_dataset(df)

fill_null_values(df)



# Data Analysis 

highest_marks(df)

lowest_marks(df)

average_marks(df)

gender_marks(df)

age_marks(df)

city_marks(df)

study_hours_marks(df)
 
english_marks_study_hours(df)

math_marks_stdy_hours(df)

science_marks_stdy_hours(df)

social_science_marks_stdy_hours(df)

computer_marks_stdy_hours(df)

# Attendance Analysis

gender_attendace(df)

city_attendace(df)

age_attendance(df)

percentage_attendace(df)

scince_marks_attendance(df)

social_science_attendance(df)
 
computer_wise_attendance(df)

attendace_marks(df)


# Study Hours Wise 

study_hours_english_marks(df)

study_hours_math_marks(df)

study_hours_science_marks(df)

study_hours_social_science_marks(df)

study_hours_attendance(df)

study_hours_marks(df)


# Gender Wise 

gender_city(df)

gender_english_marks(df)

gender_science_marks(df)

gender_wise_social_science_marks(df)

gender_computer_marks(df)

gender_wise_total_marks(df)

gender_result(df)
 
gender_age(df)

# Data Visualization

student_marks(df)

attendance_analysis(df)

gender_count(df)

study_hours(df)

result_pie_chart(df)

total_marks_box_plot(df)

study_hours_vs_marks(df)

pair_plot(df)

correlation_heatmap(df)

top_students(df)

# Generate PDF

print("\n" + "=" * 60)
print("Generate PDF Report")
print("=" * 60) 
   
generate_report(df)

print("\n" + "=" * 60)
print("Project Successfully Completed")
print("=" * 60)

