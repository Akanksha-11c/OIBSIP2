import os
import time

# Clear screen function
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# BMI calculate function
def calculate_bmi(weight, height):
    return weight / (height ** 2)


# BMI category function
def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal Weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"


# Health suggestion function
def health_suggestion(category):
    suggestion = {
        "Underweight": "Eat more nutritious food and consult a doctor.",
        "Normal Weight": "Maintain your healthy lifestyle.",
        "Overweight": "Exercise regularly and control your diet.",
        "Obese": "Consult a doctor and start a weight loss plan."
    }
    return suggestion.get(category)


# Main program loop
while True:
    clear_screen()
    print("===== BMI Calculator =====")

    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (meters): "))
        age = int(input("Enter your age: "))

        if weight <= 0 or height <= 0 or age <= 0:
            print("Please enter valid positive numbers.")
            time.sleep(2)
            continue

        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)
        suggestion = health_suggestion(category)

        print("\nYour BMI is:", round(bmi, 2))
        print("Category:", category)
        print("Health Suggestion:", suggestion)

        # Save data to file
        with open("bmi_records.txt", "a") as file:
            file.write(f"Weight: {weight}, Height: {height}, Age: {age}, BMI: {round(bmi,2)}, Category: {category}\n")

    except ValueError:
        print("Invalid input! Please enter numbers only.")
        time.sleep(2)
        continue

    choice = input("\nDo you want to calculate again? (yes/no): ").lower()
    if choice != "yes":
        print("Thank you for using BMI Calculator 😊")
        break