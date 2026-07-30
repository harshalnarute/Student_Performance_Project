import os

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Image,
    Spacer
)

def generate_report(df):
    
    os.makedirs("reports",exist_ok=True)
    
    pdf = SimpleDocTemplate(
        "reports/Final_Report.pdf"
    )
    
    styles = getSampleStyleSheet()
    elements = []
    
    
# Title

    elements.append(
        Paragraph(
            "Student Exploratory Data Analysis Report",
            styles['Title']
        )
    )
    elements.append(Spacer(1,20))
    
# Dataset Summery
    elements.append(
        Paragraph(
            "<b>Dataset Summery</b>",
            styles['Heading2']
        )
    )
    elements.append(
        Paragraph(
            f"Total Students : {df.count()}",
            styles['BodyText']
        )
    )
    elements.append(
        Paragraph(
            
            f"Total Columns :{len(df.columns)}",
            styles['BodyText']
        )
    )
    
    elements.append(
        Paragraph(
            "<b>Missing Values</b>",
            styles["Heading2"]
        )
    )

    missing = df.isnull().sum()
    
    for col, value in missing.items():
        elements.append(
            Paragraph(
                f"{col} : {value}",
                styles["BodyText"]
            )
        )
    
    elements.append(Spacer(1, 20))
    
    # Top 10 Students
    elements.append(
        Paragraph(
            "<b>Top 10 Students</b>",
            styles["Heading2"]
        )
    )
    
    top_students = df.sort_values(
        by="Total_Marks",
        ascending=False
        )[["Student_Name", "Total_Marks"]].head(10)

    for _, row in top_students.iterrows():
        elements.append(
            Paragraph(
                f"{row['Student_Name']} : {row['Total_Marks']}",
                styles["BodyText"]
            )
        )

    elements.append(Spacer(1, 20))
    
    # Lowest Mark Students
    elements.append(
        Paragraph(
            "<b>Lowest 10 Students</b>",
            styles['Heading2']
        )
    )
    
    lowest_student = df.sort_values(
        by = "Total_Marks",
        ascending = False
    )[["Student_Name", "Total_Marks"]].tail(10)
    
    for _,row in lowest_student.iterrows():
        elements.append(
            Paragraph(
                f"{row['Student_Name']} : {row['Total_Marks']}",
                styles["BodyText"]
            )
        )

    
# Marks Analysis

    elements.append(
        Paragraph(
            "<b>Marks Analysis</b>",
            styles['Heading2']
        )
    )
    elements.append(
        Paragraph(
            f"Highest Marks : Rs.{df['Total_Marks'].max()}",
            styles['BodyText']
        )
    )
    elements.append(
        Paragraph(
            f"Lowest Marks : {df['Total_Marks'].min()}",
            styles['BodyText']
        )
    )
    elements.append(
        Paragraph(
            f"Average Marks : {df['Total_Marks'].mean()}",
            styles['BodyText']
        )
    )
    elements.append(Spacer(1,20))

# Bussiness Insights

    elements.append(
        Paragraph(
            "<b>Bussiness Insights</b>",
            styles['Heading2']
        )
    )
    
    elements.append(
        Paragraph(
            f"Highest Marks Gender:"
            f"{df.groupby('Gender')['Total_Marks'].mean().idxmax()}",
            styles['BodyText']
        )
    )
    
    elements.append(
        Paragraph(
            f"Highest Marks City:"
            f"{df.groupby('City')['Total_Marks'].mean().idxmax()}",
            styles['BodyText']
        )
    )
    
# Statical summmery

    elements.append(
        Paragraph(
            "<b>Statistical Summary</b>",
            styles["Heading2"]
        )
    )

    summary = df.describe()

    for column in summary.columns:
        elements.append(
            Paragraph(
                f"<b>{column}</b>",
                styles["Heading3"])
        )

        for stat in summary.index:
            elements.append(
                Paragraph(
                    f"{stat} : {summary.loc[stat, column]:.2f}",
                    styles["BodyText"]
                )
            )

        elements.append(Spacer(1, 10))

    elements.append(Spacer(1, 20))  
    
# Chart inside PDF

# Mark Histogram

    elements.append(
        Paragraph(
            "Mark Histogram",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/Student_Marks.png",
            width = 400 , height = 250
        )
    )
    elements.append(Spacer(1,20))
    
# Attendance Histogram  

    elements.append(
        Paragraph(
            "Attendance Histogram",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/attendace_hist.png",
            width = 400 , height = 250
        )
    )
    
    elements.append(Spacer(1,20))

# Gender Count Plot  
    elements.append(
        Paragraph(
            "Gender Count Plot ",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/gender_countplot.png",
            width = 400 , height = 250
        )
    )
    
    elements.append(Spacer(1,20))
    
# Study Hours Bar Chart 
    elements.append(
        Paragraph(
            "Study Hours Bar Chart",
            styles['Heading2']
        )
    )
    
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/study_hours_barplot.png",
            width = 400 , height = 250
        )
    )
    
    elements.append(Spacer(1,20))
    
# Pass/Fail Pie Chart
    elements.append(
        Paragraph(
            "Pass Fail Pie Chart",
            styles['Heading2']
        )
    )
    
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/result_pass_fail.png",
            width = 400 , height = 250
        )
    )
    elements.append(Spacer(1,20))
    
#  Marks Box Plot  
    elements.append(
        Paragraph(
            "Marks Box Plot",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/total_marks_boxplot.png",
            width=400,height=250
        )
    )
    elements.append(Spacer(1,20))
    
#  Scatter Plot (Study Hours vs Marks)  
    elements.append(
        Paragraph(
            " Scatter Plot (Study Hours vs Marks)",
            styles['Heading2']
        )
    )
    
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/study_hours_vs_marks.png",
            width = 400 , height = 250
        )
    )
    elements.append(Spacer(1,20))

#  Pair Plot  
    elements.append(
        Paragraph(
            "Pair Plot:",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/pair_plot.png",
            width = 400 , height = 250
        )
    )
    
    elements.append(Spacer(1,20))


# Correlation Heatmap
    elements.append(
        Paragraph(
            "Correlation Heatmap",
            styles['Heading2']
        )
    )
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/correlation_heatmap.png",
            width = 400 , height = 250
        )
    )
    elements.append(Spacer(1,20))
    
#  Top Students Bar Chart 
    elements.append(
        Paragraph(
            "Top Students Bar Chart",
            styles['Heading2']
        )
    )
    
    elements.append(Spacer(1,10))
    
    elements.append(
        Image(
            "images/top_students_barplot.png",
            width = 400 , height = 250
        )
    )
    elements.append(Spacer(1,20))
    
# Recomandation

    elements.append(
        Paragraph(
            "<b>Recomandation</b>",
            styles['Heading2']
            
        )
    )
    
    elements.append(
        Paragraph(
            "1. Improve student attendance to enhance academic performance.",
            styles['BodyText']
        )
    )
    
    elements.append(
        Paragraph(
            "2.Encourage students to maintain consistent daily study hours.",
            styles['BodyText']
        )
    )
    
    elements.append(
        Paragraph(
            "3.Provide remedial classes for low-performing students.",
            styles['BodyText']
        )
    )
    
    elements.append(
        Paragraph(
            "4. Offer additional support in subjects with lower average marks.",
            styles['BodyText']
        )
    )

    pdf.build(elements)
    print("="*50)
    print("Final_Report.pdf Generated Successfully")
    print("="*50)
    
    
    