# FitTrack - Workout Tracker
# Sprint 2: Code Change 1

def log_workout():
    print("\nWelcome to FitTrack!")
    exercise = input("Enter exercise name: ")
    sets = int(input("Enter number of sets: "))
    reps = int(input("Enter number of reps: "))
    weight = float(input("Enter weight lifted (lbs): "))

    print("\nWorkout Summary")
    print("Exercise:", exercise)
    print("Sets:", sets)
    print("Reps:", reps)
    print("Weight:", weight, "lbs")


if __name__ == "__main__":
    log_workout() 
