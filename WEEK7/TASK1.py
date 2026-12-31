week7.json


def read(file_path):
    """Read a JSON file and display the place info and each bot's stats."""
    # Open the specified file for reading
    file = open(file_path, "r")

    # Load in the entire JSON content of the file
    data = json.load(file)

    # Display the location and population size
    print(f"Place Name: {data['location']}")
    print(f"Population Size: {data['population']}")

    # Display the name and stats for each bot in the loaded data
    for bot in data["bots"]:
        print(f"{bot['name']} has the following stats: {bot['stats']}")

    # Close the file now that we're finished with it
    file.close()


def run():
    """Call read with the path to the futurama.json file."""
    read("futurama.json")


if __name__ == "__main__":
  run()