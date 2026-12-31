# Function 1
def directions():

    # Create the list
    steps = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]

    return steps


# Function 2
def menu_and_input():

    print("Please select a direction:")

    # Get the list
    steps = directions()

    # Display the list
    for index in range(len(steps)):
        print(index, ":", steps[index])

    # Get the user's choice
    choice = int(input("Enter a number from 0 to 3: "))

    # Return the selected direction
    return steps[choice]


# Function 3
def run_task4():

    # Create an empty list
    route = []

    print("Working out escape route...")

    # Repeat 5 times
    for count in range(5):

        direction = menu_and_input()

        route.append(direction)

    # Display the route
    print("Escape route:", route)


# Start the program
run_task4()