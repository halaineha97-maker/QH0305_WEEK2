# First function: directions
def directions():

# Create a list called steps
    steps = ["Move Forward", "Move Backward", "Turn Left", "Turn Right"]

 # Return the list
    return steps
# Second function: menu
def menu():

# Display a message
    print("Please select a direction:")

# Call the directions function and store the list
    steps = directions()

# Use a loop to display each direction with its index
    for index in range(len(steps)):

# Display the index number and direction
        print(index, ":", steps[index])


# Third function: run_task3
def run_task3():

    # Call the menu function
    menu()


# Call the run_task3 function
run_task3()