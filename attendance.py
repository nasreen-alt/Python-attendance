import csv
from datetime import date

FILE_NAME = "attendance.csv"

def add_student(roll, name):
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, date.today(), "Present"])

def mark_attendance():
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    status = input("Enter status (Present/Absent): ")
    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([roll, name, date.today(), status])
    print("Attendance marked successfully!")

def view_attendance():
    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            print("\nRoll | Name | Date | Status")
            print("-" * 30)
            for row in reader:
                print(" | ".join(row))
    except FileNotFoundError:
        print("No attendance records found.")

while True:
    print("\n--- Attendance Management System ---")
    print("1. Mark Attendance")
    print("2. View Attendance")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        mark_attendance()
    elif choice == "2":
        view_attendance()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")