import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from datetime import datetime

df = pd.read_csv("students.csv")

def calculate_average(marks):
    return sum(marks) / len(marks)

def calculate_grade(avg):
    if avg >= 90:
        return 'A', "Excellent"
    elif avg >= 75:
        return 'B', "Good"
    elif avg >= 50:
        return 'C', "Average"
    else:
        return 'Fail', "Needs Improvement"

def generate_pdf(student):
    file_name = f"{student['name']}_report.pdf"
    c = canvas.Canvas(file_name, pagesize=letter)

    # Background
    c.setFillColorRGB(0.85, 0.92, 1)
    c.rect(0, 0, 600, 800, fill=1)

    # Logo
    try:
        c.drawImage("Logo.png", 50, 720, width=50, height=50)
    except:
        pass

    # School Name
    c.setFont("Helvetica-Bold", 22)
    c.setFillColor(colors.darkblue)
    c.drawString(150, 740, "ABC INTERNATIONAL SCHOOL")

    # Date
    c.setFont("Helvetica", 10)
    c.drawString(400, 720, datetime.now().strftime("%d-%m-%Y"))

    # Student Info Box
    c.setFillColor(colors.white)
    c.rect(50, 650, 500, 60, fill=1)

    c.setFillColor(colors.black)
    c.drawString(60, 680, f"Name: {student['name']}")
    c.drawString(60, 660, f"ID: {student['id']}")

    # Table Header
    c.setFillColor(colors.grey)
    c.rect(50, 600, 500, 30, fill=1)

    c.setFillColor(colors.white)
    c.drawString(100, 610, "Subject")
    c.drawString(400, 610, "Marks")

    # Table Rows
    y = 570
    c.setFillColor(colors.black)

    for subject, mark in student['marks'].items():
        c.rect(50, y-10, 500, 30, fill=0)
        c.drawString(100, y, subject)
        c.drawString(400, y, str(mark))
        y -= 40

    # Results
    avg = calculate_average(list(student['marks'].values()))
    grade, remark = calculate_grade(avg)

    c.drawString(50, y-20, f"Average: {avg:.2f}")
    c.drawString(50, y-40, f"Grade: {grade}")
    c.drawString(50, y-60, f"Remark: {remark}")

    #  Signature
    c.drawString(400, y-100, "Principal signature")
    c.line(380, y-105, 500, y-105)

    c.save()
    print(f" Advanced PDF Created: {file_name}")


# INPUT
name = input("Enter student name: ")

student_data = df[df['name'].str.lower() == name.lower()]

if not student_data.empty:
    row = student_data.iloc[0]

    student = {
        "id": row['id'],
        "name": row['name'],
        "marks": {
            "Math": row['math'],
            "Science": row['science'],
            "English": row['english']
        }
    }

    generate_pdf(student)

else:
    print("Student not found")