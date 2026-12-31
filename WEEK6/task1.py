


def search_books(file_path):
    """Read a books file, separate section headers from book titles, and return formatted text."""
    # Notify the user that searching has started
    print("Searching...", end="")

    # Initialize accumulators for sections and books
    sections = ""
    books = "Books:\n"

    # Open the file for reading using a context manager (automatically closes the file)
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            # Strip trailing whitespace/newlines before checking and re-adding a single \n
            cleaned_line = line.strip()

            # Skip completely empty lines if any exist
            if not cleaned_line:
                continue

            if cleaned_line.startswith("Section"):
                sections += f"{cleaned_line}\n"
            else:
                books += f"{cleaned_line}\n"

    # Notify the user that searching has finished
    print("Done!")

    # Return combined sections and books separated by two newline characters
    return f"{sections}\n\n{books}"


def save(file_path, data):
    """Write the given string data to the specified file path."""
    # Notify the user that saving has started
    print("Saving...", end="")

    # Open the file for writing and write the data
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(data)

    # Notify the user that saving has finished
    print("Done!")


def run_task4():
    """Run Task 4 by searching books.txt and saving the output to section-books.txt."""
    # Search for sections and books using the required filename
    data = search_books("books.txt")

    # Save the formatted output to section-books.txt
    save("section-books.txt", data)


if __name__ == "__main__":
    # If running from the parent folder and week6/books.txt exists, change into week6
    # so "books.txt" and "section-books.txt" resolve inside the week6 directory.
    if not os.path.exists("books.txt") and os.path.exists("week6/books.txt"):
        os.chdir("week6")

    run_task4()