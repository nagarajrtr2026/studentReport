# Student Report Card Generator

## Overview

This project is a Python-based application that generates a structured report card for students using data from a CSV file. It calculates the average marks, assigns grades, and produces a formatted PDF report.

## Features

* Reads student data from a CSV file
* Searches student details by name
* Calculates average marks
* Assigns grades based on performance
* Generates a styled PDF report card
* Includes header, subject marks, grade, and signature section

## Technologies Used

* Python
* Pandas
* ReportLab

## Project Structure

```
student_report/
├── main.py
├── students.csv
├── logo.png (optional)
```

## Dataset Format

The CSV file should follow this structure:

```
id,name,math,science,english
101,Kavin,90,85,80
102,Arun,70,60,75
```

## How to Run

1. Install required libraries:

```
pip install pandas reportlab
```

2. Run the program:

```
python main.py
```

3. Enter the student name when prompted.

4. The PDF report will be generated in the same folder.

## Output

The generated report includes:

* School name header
* Student details
* Subject-wise marks
* Average score
* Grade and remarks
* Signature section

## Future Improvements

* Web interface using Flask
* Bulk report generation for multiple students
* Data visualization and analytics
* AI-based performance insights

## License

This project is for educational purposes.
