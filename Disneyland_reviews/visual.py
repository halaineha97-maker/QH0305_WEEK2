# VISUAL.PY
# Creates charts for Disneyland review data

import matplotlib.pyplot as plt


# STEP 10: Most Reviewed Parks - Pie Chart

def most_reviewed_parks(data):

    park_names = []

    review_counts = []

    for row in data[1:]:

        park = row[4]

        if park in park_names:

            index = park_names.index(park)

            review_counts[index] += 1

        else:

            park_names.append(park)

            review_counts.append(1)

    plt.pie(review_counts, labels=park_names, autopct="%1.1f%%")

    plt.title("Number of Reviews for Each Park")

    plt.show()


# STEP 11: Park Ranking by Nationality - Bar Chart

def park_ranking_by_nationality(data, park):

    locations = []

    totals = []

    counts = []

    for row in data[1:]:

        if row[4].lower() == park.lower():

            location = row[3]

            rating = float(row[1])

            if location in locations:

                index = locations.index(location)

                totals[index] += rating

                counts[index] += 1

            else:

                locations.append(location)

                totals.append(rating)

                counts.append(1)

    results = []

    for i in range(len(locations)):

        if counts[i] >= 2:

            average = totals[i] / counts[i]

            results.append([locations[i], average])

    results.sort(key=lambda x: x[1], reverse=True)

    results = results[:10]

    if len(results) > 0:

        location_names = []

        average_ratings = []

        for result in results:

            location_names.append(result[0])

            average_ratings.append(result[1])

        plt.bar(location_names, average_ratings)

        plt.title("Top 10 Locations by Average Rating")

        plt.xlabel("Reviewer Location")

        plt.ylabel("Average Rating")

        plt.xticks(rotation=45)

        plt.tight_layout()

        plt.show()

    else:

        print("No locations found with at least two reviews.")


# STEP 12: Average Rating per Month by Park - Bar Chart

def average_rating_by_month(data, park):

    months = ["January", "February", "March", "April",
              "May", "June", "July", "August",
              "September", "October", "November", "December"]

    totals = [0] * 12

    counts = [0] * 12

    for row in data[1:]:

        if len(row) < 5:
            continue

        if row[4].lower() == park.lower():

            date = row[2].strip()

            if len(date) == 7 and "-" in date:

                try:

                    month_number = int(date.split("-")[1])

                    if 1 <= month_number <= 12:

                        totals[month_number - 1] += float(row[1])

                        counts[month_number - 1] += 1

                except ValueError:

                    continue

    average_ratings = []

    for i in range(12):

        if counts[i] > 0:

            average = totals[i] / counts[i]

        else:

            average = 0

        average_ratings.append(average)

    plt.bar(months, average_ratings)

    plt.title("Average Rating per Month for " + park)

    plt.xlabel("Month")

    plt.ylabel("Average Rating")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.show()