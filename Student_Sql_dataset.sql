CREATE DATABASE students;
USE students;

CREATE TABLE Student_Performance (
    Student_ID VARCHAR(10) PRIMARY KEY,
    Student_Name VARCHAR(100),
    Gender VARCHAR(10),
    Age INT,
    City VARCHAR(50),
    Attendance DECIMAL(5,2),
    Study_Hours DECIMAL(3,1),
    Parental_Education VARCHAR(30),
    English_Marks DECIMAL(5,2),
    Mathematics_Marks DECIMAL(5,2),
    Science_Marks DECIMAL(5,2),
    Social_Science_Marks DECIMAL(5,2),
    Computer_Marks DECIMAL(5,2),
    Total_Marks DECIMAL(6,2),
    Percentage DECIMAL(5,2),
    Result VARCHAR(10)
);

-- Total Count of the Students Dataset 
SELECT COUNT(*) FROM Student_Performance;

-- Average Marks of thee Students
SELECT AVG(Total_Marks) FROM Student_Performance;

-- Top 10 Marks of the students
SELECT * FROM Student_Performance
ORDER BY Total_Marks 
DESC LIMIT 10 ;    

-- Gender Wise Performance 
SELECT Gender,SUM(Total_Marks) as Gender_Performance 
FROM Student_Performance 
GROUP BY Gender;

-- Average Attendace of the Students
SELECT AVG(Attendance) as Attendace_Average FROM Student_Performance; 

-- Students Percentage whose score above 90 %
SELECT * FROM Student_Performance WHERE Percentage >= 90 ;
 
-- Analyze Students Marks Based on Parents Education
SELECT Parental_Education,SUM(Total_Marks) as Student_Analyze 
From Student_Performance
GROUP BY Parental_Education; 

-- Students Average Study Marks
SELECT AVG(Study_Hours) as Average_Study_Hours FROM Student_Performance;

-- Create a Pass and Fail Based on Percentage 
SELECT * ,
		CASE
			WHEN PERCENTAGE >= 35 THEN "Pass"
            ELSE "Fail"
            END AS Passing_Status
FROM Student_Performance;
 