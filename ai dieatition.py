
# AI Dietitian System
# Author: AI Dietitian Project
# Requirements: Python 3.x

def calculate_bmi(weight, height):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)


def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"


def calorie_needs(weight, height, age, gender, activity):
    if gender.lower() == "male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    activity_multiplier = {
        "low": 1.2,
        "moderate": 1.55,
        "high": 1.9
    }

    calories = bmr * activity_multiplier.get(activity, 1.2)
    return int(calories)


def diet_plan(category):
    plans = {
        "Underweight": """
        Diet Plan:
        - Breakfast: Milk, banana, eggs
        - Lunch: Rice, chicken, vegetables
        - Dinner: Chapati, paneer
        - Snacks: Nuts, peanut butter
        """,

        "Normal weight": """
        Diet Plan:
        - Breakfast: Oats, fruits, dry fruits
        - Lunch: Rice, dal, vegetables
        - Dinner: Chapati, salad
        - Snacks: Fruits, yogurt
        """,

        "Overweight": """
        Diet Plan:
        - Breakfast: Green tea, oats
        - Lunch: Brown rice, vegetables
        - Dinner: Salad, soup
        - Snacks: Fruits
        """,

        "Obese": """
        Diet Plan:
        - Breakfast: Lemon water, oats
        - Lunch: Salad, grilled vegetables
        - Dinner: Soup, salad
        - Snacks: Nuts (limited)
        """
    }

    return plans.get(category, "No plan available")


# Main Program
print("===== AI Dietitian System =====")

name = input("Enter your name: ")
age = int(input("Enter age: "))
gender = input("Enter gender (male/female): ")
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (cm): "))
activity = input("Activity level (low/moderate/high): ")

bmi = calculate_bmi(weight, height)
category = bmi_category(bmi)
calories = calorie_needs(weight, height, age, gender, activity)

print("\n===== RESULT =====")
print("Name:", name)
print("BMI:", bmi)
print("Category:", category)
print("Daily Calories Needed:", calories)
print(diet_plan(category))
