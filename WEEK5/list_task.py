# Create the first function called movements
def movements():

    # Create a list called path
    path = ["Move Forward", 10, "Move Backward", 5,
            "Move Left", 3, "Move Right", 1]

    # Return the list
    return path


# Create the second function called run_task2
def run_task2():

    # Display the starting message
    print("Moving...")

    # Call the movements function and store the list
    path = movements()

    # Display each movement with its number of steps
    print(path[0], "for", path[1], "steps")
    print(path[2], "for", path[3], "steps")
    print(path[4], "for", path[5], "steps")
    print(path[6], "for", path[7], "steps")


# Call the run_task2 function
run_task2()