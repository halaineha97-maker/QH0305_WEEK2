# PROCESS.PY
# Processes Disneyland review data


# STEP 7: View Reviews by Park

def view_reviews_by_park(data, park):

    found = False

    for row in data[1:]:

        if row[4].lower() == park.lower():

            print(row)

            found = True

    if found == False:

        print("No reviews found for this park.")


# STEP 8: Count Reviews by Park and Reviewer Location

def count_reviews_by_location(data, park, location):

    count = 0

    for row in data[1:]:

        if row[4].lower() == park.lower() and row[3].lower() == location.lower():

            count = count + 1

    print("Number of reviews:", count)


# STEP 9: Average Score per Year by Park

def average_score_by_year(data, park, year):

    total = 0

    count = 0

    for row in data[1:]:

        if row[4].lower() == park.lower() and row[2].startswith(year):

            total = total + float(row[1])

            count = count + 1

    if count > 0:

        average = total / count

        print("Average rating:", round(average, 2))

    else:

        print("No reviews found.")


# STEP 13: Average Score per Park by Reviewer Location

def average_score_by_location(data):

    parks = []

    totals = []

    counts = []

    for row in data[1:]:

        park = row[4]

        location = row[3]

        rating = float(row[1])

        key = [park, location]

        if key in parks:

            index = parks.index(key)

            totals[index] = totals[index] + rating

            counts[index] = counts[index] + 1

        else:

            parks.append(key)

            totals.append(rating)

            counts.append(1)

    print("\nAverage Rating per Park by Reviewer Location")

    for i in range(len(parks)):

        average = totals[i] / counts[i]

        print(
            "Park:", parks[i][0],
            "| Location:", parks[i][1],
            "| Average Rating:", round(average, 2)
        )