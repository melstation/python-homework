def get_positive_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number > 0:
                return number
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Please enter a valid number.")


def get_passengers():
    while True:
        try:
            passengers = int(input("Number of passengers: "))
            if passengers > 0:
                return passengers
            print("The number of passengers must be positive.")
        except ValueError:
            print("Please enter a whole number.")


def get_yes_no(prompt):
    while True:
        answer = input(prompt).lower()
        if answer == "yes":
            return True
        elif answer == "no":
            return False
        print("Please enter yes or no.")


def calculate_fare(distance, rush_hour, late_night, passengers):
    fare = 3.00 + 2.50 * distance
    if rush_hour:
        fare += 2.50
    if late_night:
        fare += 1.00
    if passengers > 4:
        fare += 5.00
    return fare


distance = get_positive_number("Trip distance in miles: ")
rush_hour = get_yes_no("Is the trip during rush hour? (yes/no): ")
late_night = get_yes_no("Is the trip late at night? (yes/no): ")
passengers = get_passengers()
total = calculate_fare(distance, rush_hour, late_night, passengers)
print(f"Estimated taxi fare: ${total:.2f}")
