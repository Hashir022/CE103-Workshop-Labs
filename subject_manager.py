from datetime import datetime
import matplotlib.pyplot as plt

# Main data structure: List of dictionaries to store subjects
subjects = []

# Pre-loaded sample data (Taake demo/viva mein foran test kar sakein, aap isay khali [] bhi rakh sakte hain)
subjects = [
    {"name": "Computer Programming", "total_topics": 20, "completed_topics": 14, "exam_date": "2026-12-20", "study_hours": 12.5},
    {"name": "Applied Physics", "total_topics": 15, "completed_topics": 5, "exam_date": "2026-12-15", "study_hours": 6.0},
    {"name": "Calculus", "total_topics": 18, "completed_topics": 18, "exam_date": "2026-12-25", "study_hours": 15.0}
]

# Helper function to validate date format (YYYY-MM-DD)
def get_valid_date():
    while True:
        date_str = input("Enter Exam Date (YYYY-MM-DD, e.g., 2026-12-25): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("❌ Invalid date format! Please use YYYY-MM-DD (e.g., 2026-12-25).")

# Helper function to calculate days remaining
def calculate_days_left(exam_date_str):
    exam_date = datetime.strptime(exam_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    return (exam_date - today).days

# Helper function to calculate preparation percentage
def calculate_prep_percentage(completed, total):
    if total == 0:
        return 0.0
    return (completed / total) * 100

# 1. Subject Manager (Add, View, Update)
def subject_manager():
    while True:
        print("\n--- SUBJECT MANAGER ---")
        print("1. Add New Subject")
        print("2. View All Subjects")
        print("3. Update Completed Topics")
        print("4. Back to Main Menu")
        choice = input("Choose an option (1-4): ").strip()

        if choice == '1':
            name = input("Enter Subject Name: ").strip()
            if not name:
                print("❌ Subject name cannot be empty!")
                continue
            try:
                total = int(input("Enter Total Topics: "))
                completed = int(input("Enter Completed Topics: "))
                if total <= 0 or completed < 0 or completed > total:
                    print("❌ Error: Total topics must be > 0, and completed topics cannot exceed total!")
                    continue
            except ValueError:
                print("❌ Please enter valid whole numbers!")
                continue

            exam_date = get_valid_date()
            subjects.append({
                "name": name,
                "total_topics": total,
                "completed_topics": completed,
                "exam_date": exam_date,
                "study_hours": 0.0
            })
            print(f"✅ '{name}' added successfully!")

        elif choice == '2':
            if not subjects:
                print("⚠️ No subjects found. Please add a subject first.")
            else:
                print("\n--- SAVED SUBJECTS ---")
                for i, sub in enumerate(subjects, start=1):
                    print(f"{i}. {sub['name']} | Topics: {sub['completed_topics']}/{sub['total_topics']} | Exam: {sub['exam_date']} | Hours: {sub['study_hours']}")

        elif choice == '3':
            if not subjects:
                print("⚠️ No subjects available to update.")
                continue
            for i, sub in enumerate(subjects, start=1):
                print(f"{i}. {sub['name']} ({sub['completed_topics']}/{sub['total_topics']})")
            try:
                idx = int(input("Select subject number to update: ")) - 1
                if 0 <= idx < len(subjects):
                    new_comp = int(input(f"Enter new completed topics (Max {subjects[idx]['total_topics']}): "))
                    if 0 <= new_comp <= subjects[idx]['total_topics']:
                        subjects[idx]['completed_topics'] = new_comp
                        print("✅ Progress updated!")
                    else:
                        print("❌ Invalid number of topics!")
                else:
                    print("❌ Invalid subject selection!")
            except ValueError:
                print("❌ Please enter a valid number!")

        elif choice == '4':
            break
        else:
            print("❌ Invalid choice. Try again.")

# 2. Exam Countdown
def exam_countdown():
    print("\n--- EXAM COUNTDOWN ---")
    if not subjects:
        print("⚠️ No subjects added yet.")
        return

    for sub in subjects:
        days = calculate_days_left(sub['exam_date'])
        if days > 0:
            print(f"📅 {sub['name']}: {days} days left (Exam Date: {sub['exam_date']})")
        elif days == 0:
            print(f"🚨 {sub['name']}: Exam is TODAY!")
        else:
            print(f"✔️ {sub['name']}: Exam already passed ({abs(days)} days ago)")

# 3. Study Time Tracker
def study_time_tracker():
    print("\n--- STUDY TIME TRACKER ---")
    if not subjects:
        print("⚠️ No subjects added yet.")
        return

    for i, sub in enumerate(subjects, start=1):
        print(f"{i}. {sub['name']} (Current Hours: {sub['study_hours']})")

    try:
        idx = int(input("Select subject number to log hours (or 0 to just view total): ")) - 1
        if idx == -1:
            pass
        elif 0 <= idx < len(subjects):
            hrs = float(input("Enter hours studied today: "))
            if hrs > 0:
                subjects[idx]['study_hours'] += hrs
                print(f"✅ Added {hrs} hours to {subjects[idx]['name']}!")
            else:
                print("❌ Hours must be greater than 0.")
        else:
            print("❌ Invalid subject number.")
    except ValueError:
        print("❌ Please enter a valid number.")

    total_hours = sum(sub['study_hours'] for sub in subjects)
    print(f"\n⏱️ Total Hours Studied Across All Subjects: {total_hours:.1f} hrs")

# 4. Exam Readiness Analyzer
def exam_readiness_analyzer():
    print("\n--- EXAM READINESS ANALYZER ---")
    if not subjects:
        print("⚠️ No subjects added yet.")
        return

    for sub in subjects:
        prep = calculate_prep_percentage(sub['completed_topics'], sub['total_topics'])
        status = "Ready 🎉" if prep >= 80 else ("Moderate 👍" if prep >= 50 else "Needs Attention ⚠️")
        print(f"📘 {sub['name']}: {prep:.1f}% prepared ({sub['completed_topics']}/{sub['total_topics']} topics) -> {status}")

# 5. Priority Recommendation
def priority_recommendation():
    print("\n--- PRIORITY RECOMMENDATION ---")
    if not subjects:
        print("⚠️ No subjects added yet.")