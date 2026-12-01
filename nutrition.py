def log_meals():
    print("\nWelcome to FitTrack Nutrition Tracker!")

    meals = []
    total_calories = 0
    total_protein = 0

    while True:
        meal = input("\nEnter meal name (or 'done'): ")

        if meal.lower() == "done":
            break

        try:
            calories = float(input("Enter calories: "))
            protein = float(input("Enter protein (grams): "))

            if calories < 0 or protein < 0:
                print("Values cannot be negative.")
                continue

        except ValueError:
            print("Please enter valid numbers.")
            continue

        meals.append((meal, calories, protein))
        total_calories += calories
        total_protein += protein

        print("Meal recorded successfully!")

    print("\nDaily Nutrition Summary")

    for meal, calories, protein in meals:
        print(f"{meal}: {calories} calories, "
              f"{protein}g protein")

    print(f"\nTotal Calories: {total_calories}")
    print(f"Total Protein: {total_protein}g")


if __name__ == "__main__":
    log_meals()
