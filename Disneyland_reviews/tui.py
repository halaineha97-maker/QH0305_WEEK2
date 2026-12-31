# TUI.PY
# Displays all program menus


# STEP 3: Main Menu

def main_menu():

    print("\nPlease enter your menu choice:")

    print("[A] View Data")

    print("[B] Visualise Data")

    print("[C] Export Data")

    print("[X] Exit")

    choice = input("Enter your choice: ").upper()

    return choice


# STEP 4: View Data Submenu

def view_data_menu():

    print("\nPlease choose an option:")

    print("[A] View Reviews by Park")

    print("[B] Number of Reviews by Park and Reviewer Location")

    print("[C] Average Score per Year by Park")

    print("[D] Average Score per Park by Reviewer Location")

    choice = input("Enter your choice: ").upper()

    return choice


# STEP 5: Visualise Data Submenu

def visualise_data_menu():

    print("\nPlease choose an option:")

    print("[A] Most Reviewed Parks")

    print("[B] Park Ranking by Nationality")

    print("[C] Average Rating per Month by Park")

    choice = input("Enter your choice: ").upper()

    return choice


# STEP 14: Export Data Submenu

def export_data_menu():

    print("\nChoose an export format:")

    print("[A] TXT")

    print("[B] CSV")

    print("[C] JSON")

    choice = input("Enter your choice: ").upper()

    return choice