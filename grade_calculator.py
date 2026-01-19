# Grade Calculator Program
# Demonstrates conditional statements, logical flow,
# nested conditions, and testing with multiple inputs

mode = input("Enter mode (single/test): ").lower()

# ---------- SINGLE INPUT MODE ----------
if mode == "single":
    try:
        marks = int(input("Enter marks (0-100): "))

        # Validation
        if marks < 0 or marks > 100:
            print("Invalid marks! Please enter marks between 0 and 100.")

        # Grade calculation
        elif marks >= 90:
            grade = "A+"
        elif marks >= 75:
            grade = "A"
        elif marks >= 60:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "Fail"

        print("Your Grade:", grade)

        # Nested business rules
        if grade == "A+":
            print("Excellent performance! Distinction awarded.")
        elif grade == "Fail":
            print("Better luck next time.")
        else:
            print("Keep improving!")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

# ---------- TEST MODE (MULTIPLE INPUTS) ----------
elif mode == "test":
    test_marks = [95, 85, 65, 45, 120, -5]

    for marks in test_marks:
        print("\nTesting marks:", marks)

        if marks < 0 or marks > 100:
            print("Invalid marks! Please enter marks between 0 and 100.")
        elif marks >= 90:
            grade = "A+"
        elif marks >= 75:
            grade = "A"
        elif marks >= 60:
            grade = "B"
        elif marks >= 50:
            grade = "C"
        else:
            grade = "Fail"

        print("Grade:", grade)

        # Messages in test mode also
        if grade == "A+":
            print("Excellent performance! Distinction awarded.")
        elif grade == "Fail":
            print("Better luck next time.")
        else:
            print("Keep improving!")

# ---------- INVALID MODE ----------
else:
    print("Invalid mode selected. Please enter 'single' or 'test'.")
