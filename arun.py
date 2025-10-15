# Name: Arun Yadav 
# Date: 14-Oct-2025
# Project: Daily Calorie Tracker


import datetime

# Task 1: Welcome Message
print("=====================================")
print("  Welcome to the Daily Calorie Tracker")
print("=====================================")
print("This tool helps you log meals, track total and average calories,")
print("and check if you stayed within your daily limit.\n")

# Task 2: Input & Data Collection
meals = []
calories = []

num_meals = int(input("How many meals did you have today? "))

for i in range(num_meals):
    meal_name = input(f"Enter name of meal #{i+1}: ")
    cal_value = float(input(f"Enter calories for {meal_name}: "))
    meals.append(meal_name)
    calories.append(cal_value)

# Task 3: Calorie Calculations
total_cal = sum(calories)
avg_cal = total_cal / len(calories)
daily_limit = float(input("\nEnter your daily calorie limit: "))

# Task 4: Exceed Limit Warning System
if total_cal > daily_limit:
    status_msg = "⚠ You exceeded your daily calorie limit!"
else:
    status_msg = "✅ Great job! You're within your daily limit."

# Task 5: Neatly Formatted Output
print("\n========== DAILY SUMMARY ==========")
print("Meal Name\tCalories")
print("------------------------------------")
for meal, cal in zip(meals, calories):
    print(f"{meal}\t\t{cal}")
print("------------------------------------")
print(f"Total:\t\t{total_cal}")
print(f"Average:\t{avg_cal:.2f}")
print("------------------------------------")
print(status_msg)
print("=====================================\n")
