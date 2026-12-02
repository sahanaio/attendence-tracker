import json
import os

DATA_FILE = "records.json"


def load_records():
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read existing records. Starting fresh.")
        return {}


def save_records(records):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4)


def prompt_int(label):
    while True:
        raw = input(label).strip()
        try:
            return int(raw)
        except ValueError:
            print("Please enter a valid whole number.")


def prompt_float(label):
    while True:
        raw = input(label).strip()
        try:
            return float(raw)
        except ValueError:
            print("Please enter a valid number.")


def add_subject(records):
    subject = input("Enter subject name: ").strip()
    if not subject:
        print("Subject name cannot be empty.")
        return

    attended = prompt_int("Classes attended: ")
    total = prompt_int("Total classes held: ")
    marks = prompt_float("Current marks percentage (0-100): ")

    if total <= 0 or attended < 0 or attended > total:
        print("Invalid class counts. Ensure 0 <= attended <= total and total > 0.")
        return

    if marks < 0 or marks > 100:
        print("Invalid marks percentage. Enter a value between 0 and 100.")
        return

    records[subject] = {
        "attended": attended,
        "total": total,
        "marks": marks,
    }
    save_records(records)
    print(f"Saved '{subject}'.")


def view_summary(records):
    if not records:
        print("No subjects recorded yet.")
        return

    print("\n--- Academic Summary ---")
    for subject, info in records.items():
        pct = (info["attended"] / info["total"]) * 100
        status = "Eligible (75%+)" if pct >= 75 else "Shortage (<75%)"
        badge = " [90%+ Badge]" if pct > 90 else ""
        print(
            f"{subject}: Attendance {info['attended']}/{info['total']} "
            f"({pct:.1f}% - {status}){badge} | Marks: {info['marks']:.1f}%"
        )
    print("------------------------\n")


def main():
    records = load_records()
    while True:
        print("\n1. Add / Update Subject")
        print("2. View Attendance & Marks Summary")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_subject(records)
        elif choice == "2":
            view_summary(records)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")


if __name__ == "__main__":
    main()