import csv
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


# Study Session Class
class StudySession:

    def __init__(self, subject, day, minutes):
        self.subject = subject
        self.day = day
        self.minutes = minutes


# CSV file name
FILE_NAME = "study_log.csv"


# Display saved sessions
def display_sessions():
    if not os.path.exists(FILE_NAME):
        print("No study records found.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        print("\nSaved Study Sessions:")
        for row in reader:
            print(row)


# Add new study session
def add_session():
    try:
        subject = input("Enter subject: ").strip()
        if not subject:
            print("Subject cannot be empty.")
            return

        day = input("Enter day (YYYY-MM-DD): ").strip()
        datetime.strptime(day, "%Y-%m-%d")

        minutes = int(input("Enter study minutes: "))

        if minutes <= 0:
            print("Minutes must be greater than zero.")
            return

        session = StudySession(subject, day, minutes)

        file_exists = os.path.exists(FILE_NAME)

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(FILE_NAME) == 0:
                writer.writerow(["subject", "day", "minutes"])

            writer.writerow([
                session.subject,
                session.day,
                session.minutes
            ])

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input. Enter a valid date and positive number of minutes.")

    except OSError as error:
        print("File error:", error)


# Analyze study time
def analyze_sessions():
    try:
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No records available for analysis.")
            return

        minutes_array = np.array(df["minutes"])

        print("\nStudy Time Analysis")
        print("Total minutes:", np.sum(minutes_array))
        print("Average minutes:", round(np.mean(minutes_array), 2))
        print("Longest session:", np.max(minutes_array))

        print("\nTotal Minutes by Subject:")
        print(df.groupby("subject")["minutes"].sum())

        print("\nTotal Minutes by Day:")
        print(df.groupby("day")["minutes"].sum().sort_index())

    except FileNotFoundError:
        print("Study CSV file not found. Add a session first.")

    except (ValueError, KeyError) as error:
        print("Data error:", error)


# Generate charts
def generate_charts():
    try:
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No records available for charts.")
            return

        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_data.plot(kind="bar")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("subject_chart.png")
        plt.close()

        day_data = df.groupby("day")["minutes"].sum().sort_index()

        plt.figure(figsize=(8, 5))
        day_data.plot(kind="line", marker="o")
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("daily_chart.png")
        plt.close()

        print("Both charts generated successfully!")

    except FileNotFoundError:
        print("Study CSV file not found.")

    except (ValueError, KeyError) as error:
        print("Chart error:", error)


# Main menu
def main():
    while True:
        print("\n===== STUDY SESSION TRACKER =====")
        print("1. Add Study Session")
        print("2. Display Saved Sessions")
        print("3. Analyze Study Time")
        print("4. Generate Charts")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_session()

        elif choice == "2":
            display_sessions()

        elif choice == "3":
            analyze_sessions()

        elif choice == "4":
            generate_charts()

        elif choice == "5":
            print("Thank you for using Study Session Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
