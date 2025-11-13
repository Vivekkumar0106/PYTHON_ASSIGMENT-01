# ------------------------------------------------------------
# Name: Vivek Kumar
# Date: 13-Nov-2025
# Project: Daily Calorie Tracker
# ------------------------------------------------------------

print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you record meals, calculate calories, and check if you exceed your daily limit.\n")

# -----------------------------
# Task 2: Input & Data Collection
# -----------------------------
meal_names = []
meal_calories = []

num_meals = int(input("How many meals do you want to enter today? "))

for i in range(num_meals):
    print(f"\nMeal {i+1}:")
    name = input("Enter meal name: ")
    calories = float(input("Enter calorie amount: "))

    meal_names.append(name)
    meal_calories.append(calories)

# -----------------------------
# Task 3: Calorie Calculations
# -----------------------------
total_calories = sum(meal_calories)
average_calories = total_calories / num_meals

print("\nYour total calorie intake today:", total_calories)
print("Average calories per meal:", round(average_calories, 2))

# -----------------------------
# Task 4: Exceed Limit Warning System
# -----------------------------
daily_limit = float(input("\nEnter your daily calorie limit: "))

if total_calories > daily_limit:
    print("⚠ WARNING: You have exceeded your daily calorie limit!")
else:
    print("✅ Great job! You are within your daily calorie limit.")

# -----------------------------
# Task 5: Neatly Formatted Output
# -----------------------------
print("\n---------- Daily Summary ----------")
print(f"{'Meal Name':<15}{'Calories'}")
print("-----------------------------------")

for meal, cal in zip(meal_names, meal_calories):
    print(f"{meal:<15}{cal}")

print("\nTotal:    ", total_calories)
print("Average:  ", round(average_calories, 2))

# -----------------------------
# Task 6 (Bonus): Save Session Log
# -----------------------------
save = input("\nDo you want to save this report to a file? (yes/no): ").lower()

if save == "yes":
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    filename = "calorie_report.txt"
    with open(filename, "w") as file:
        file.write("----- Daily Calorie Tracker Report -----\n")
        file.write(f"Timestamp: {timestamp}\n\n")
        file.write(f"{'Meal Name':<15}{'Calories'}\n")
        file.write("-----------------------------------\n")
        
        for meal, cal in zip(meal_names, meal_calories):
            file.write(f"{meal:<15}{cal}\n")

        file.write("\n")
        file.write(f"Total Calories: {total_calories}\n")
        file.write(f"Average Calories: {round(average_calories, 2)}\n")
        
        if total_calories > daily_limit:
            file.write("Status: EXCEEDED LIMIT\n")
        else:
            file.write("Status: WITHIN LIMIT\n")

    print(f"\nReport saved successfully as {filename}!")
else:
    print("\nReport not saved. Session complete.")