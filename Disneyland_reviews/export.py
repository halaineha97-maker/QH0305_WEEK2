# EXPORT.PY
# STEP 14: Export Data Using OOP

import csv
import json


class DisneylandExporter:

    # Initialise the class

    def __init__(self, data):

        self.data = data


    # Calculate statistics for each park

    def calculate_park_statistics(self):

        parks = {}

        for row in self.data[1:]:

            if len(row) < 5:
                continue

            park = row[4]

            location = row[3]

            rating = float(row[1])

            if park not in parks:

                parks[park] = {
                    "Number of Reviews": 0,
                    "Positive Reviews": 0,
                    "Total Rating": 0,
                    "Locations": set()
                }

            parks[park]["Number of Reviews"] += 1

            parks[park]["Total Rating"] += rating

            parks[park]["Locations"].add(location)

            if rating >= 4:

                parks[park]["Positive Reviews"] += 1

        results = []

        for park, details in parks.items():

            average = details["Total Rating"] / details["Number of Reviews"]

            results.append({
                "Park": park,
                "Number of Reviews": details["Number of Reviews"],
                "Positive Reviews": details["Positive Reviews"],
                "Average Review Score": round(average, 2),
                "Number of Countries": len(details["Locations"])
            })

        return results


    # Export as TXT

    def export_txt(self):

        results = self.calculate_park_statistics()

        with open("Disneyland_summary.txt", "w") as file:

            for park in results:

                for key, value in park.items():

                    file.write(key + ": " + str(value) + "\n")

                file.write("\n")

        print("TXT file exported successfully!")


    # Export as CSV

    def export_csv(self):

        results = self.calculate_park_statistics()

        if not results:
            print("No data available to export.")
            return

        with open("Disneyland_summary.csv", "w", newline="") as file:

            writer = csv.DictWriter(file, fieldnames=results[0].keys())

            writer.writeheader()

            writer.writerows(results)

        print("CSV file exported successfully!")


    # Export as JSON

    def export_json(self):

        results = self.calculate_park_statistics()

        with open("Disneyland_summary.json", "w") as file:

            json.dump(results, file, indent=4)

        print("JSON file exported successfully!")