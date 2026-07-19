import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create Image Folder Automatically
os.makedirs("images",exist_ok=True)


# Marks Histogram  
def student_marks(df):
    plt.figure(figsize= (8,5))
    sns.histplot(df['Total_Marks'],bins = 10 , kde = True )
    plt.title("Student Marks ")
    plt.xlabel("Marks")
    plt.ylabel("Count")
    plt.savefig("images/Student_Marks.png")
    plt.show()

# Attendance Histogram 
def attendance_analysis(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df['Attendance'],bins = 10,kde = True)
    plt.title("Attendace Histograph")
    plt.xlabel("Attendance")
    plt.ylabel("Count")
    plt.savefig("images/attendace_hist.png")
    plt.show()
    
# Gender Count Plot  
def gender_count(df):
    plt.figure(figsize=(8,5))
    sns.countplot(x = df['Gender'],data = df)
    plt.title("Gender Count")
    plt.xlabel("Gender")
    plt.ylabel("Students")
    plt.savefig("images/gender_countplot.png")
    plt.show()
    
    
# Study Hours Bar Chart
def study_hours(df):
    plt.figure(figsize=(8,5))
    sns.barplot(x ='Study_Hours' , y = 'Total_Marks' , data = df)
    plt.title("Study Hours-Bar Chart")
    plt.xlabel('Study Hours')
    plt.ylabel("Total Marks")
    plt.xticks(rotation = 60)
    plt.savefig("images/study_hours_barplot.png")
    plt.show()
    
# Pass/Fail Pie Chart  
def result_pie_chart(df):
    plt.figure(figsize=(8,5))
    df['Result'].value_counts().plot(
        kind = 'pie',
        autopct = "%1.1f%%",
    )
    plt.title("Result Distribution")
    plt.savefig("images/result_pass_fail.png")
    plt.show()
    
# Marks Box Plot  
def total_marks_box_plot(df):
    plt.figure(figsize=(8,5))
    sns.boxenplot(y = df['Total_Marks'])
    plt.title("Total Marks")
    plt.savefig("images/total_marks_boxplot.png")
    plt.show()
    
# Scatter Plot (Study Hours vs Marks)  
def study_hours_vs_marks(df):
    plt.figure(figsize=(8,5))
    sns.scatterplot(
        x = 'Study_Hours',
        y = 'Total_Marks',
        data = df
    )
    plt.title('Study Hours vs Marks')
    plt.savefig("images/study_hours_vs_marks.png")
    plt.show()
    

# Pair Plot
def pair_plot(df):
    plt.figure(figsize=(10, 8))

    sns.pairplot(
        df[['Study_Hours', 'Attendance','Mathematics_Marks',
            'Science_Marks','Social_Science_Marks', 'English_Marks',
            'Total_Marks', 'Percentage']]
    )

    plt.savefig("images/pair_plot.png")
    plt.show()
    

# Correlation Heatmap
def correlation_heatmap(df):
    plt.figure(figsize=(10, 8))

    corr = df[['Study_Hours', 'Attendance','Mathematics_Marks',
               'Science_Marks','Social_Science_Marks','English_Marks',
               'Total_Marks', 'Percentage']].corr()

    sns.heatmap(
        corr,
        annot=True,
        cmap='coolwarm',
        fmt='.2f',
        linewidths=0.5
    )

    plt.title("Correlation Heatmap")
    plt.savefig("images/correlation_heatmap.png")
    plt.show()
    
# Top Students Bar Chart
def top_students(df):
    plt.figure(figsize=(10, 6))

    # Top 10 students based on Percentage
    top = df.sort_values(by='Percentage', ascending=False).head(10)

    sns.barplot(
        x='Student_Name',
        y='Percentage',
        data=top
    )

    plt.title("Top 10 Students by Percentage")
    plt.xlabel("Student Name")
    plt.ylabel("Percentage")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("images/top_students_barplot.png")
    plt.show()