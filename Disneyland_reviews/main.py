# MAIN.PY
# Main program for Disneyland Review Analyser

import csv
import tui
import process
import visual
import export


# STEP 1: Display Program Title

print("--------------------------")
print("Disneyland Review Analyser")
print("--------------------------")


# STEP 2: Load Dataset

data = []

file = open("Disneyland_reviews.csv", "r", encoding="utf-8-sig")

reader = csv.reader(file)

for row in reader:
    data.append(row)

file.close()

print("Dataset loaded successfully!")
print("Total reviews:", len(data) - 1)


# STEP 3: Main Menu

while True:

    choice = tui.main_menu()


    # STEP 4: View Data Submenu

    if choice == "A":

        submenu_choice = tui.view_data_menu()


        # STEP 7: View Reviews by Park

        if submenu_choice == "A":

            park = input("Enter the park name: ")

            process.view_reviews_by_park(data, park)


        # STEP 8: Count Reviews by Park and Location

        elif submenu_choice == "B":

            park = input("Enter the park name: ")

            location = input("Enter the reviewer location: ")

            process.count_reviews_by_location(data, park, location)


        # STEP 9: Average Score per Year by Park

        elif submenu_choice == "C":

            park = input("Enter the park name: ")

            year = input("Enter the year: ")

            process.average_score_by_year(data, park, year)


        # STEP 13: Average Score per Park by Reviewer Location

        elif submenu_choice == "D":

            process.average_score_by_location(data)


        else:

            print("Invalid submenu choice.")


    # STEP 5: Visualise Data Submenu

    elif choice == "B":

        submenu_choice = tui.visualise_data_menu()


        # STEP 10: Most Reviewed Parks

        if submenu_choice == "A":

            visual.most_reviewed_parks(data)


        # STEP 11: Park Ranking by Nationality

        elif submenu_choice == "B":

            park = input("Enter the park name: ")

            visual.park_ranking_by_nationality(data, park)


        # STEP 12: Average Rating per Month by Park

        elif submenu_choice == "C":

            park = input("Enter the park name: ")

            visual.average_rating_by_month(data, park)


        else:

            print("Invalid submenu choice.")


    # STEP 14: Export Data

    elif choice == "C":

        export_choice = tui.export_data_menu()

        exporter = export.DisneylandExporter(data)

        if export_choice == "A":

            exporter.export_txt()

        elif export_choice == "B":

            exporter.export_csv()

        elif export_choice == "C":

            exporter.export_json()

        else:

            print("Invalid export choice.")


    # STEP 6: Exit Program

    elif choice == "X":

        print("You selected: Exit")

        print("Goodbye!")

        break


    else:

        print("Invalid choice. Please try again.")