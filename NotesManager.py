def add_note(text):
    """Append a new note to the notes file."""
    with open("notes.txt", "a") as file:
        file.write(text+"\n")

def view_notes():
    """Display all saved notes."""
    with open("notes.txt", "r") as file:
        content = file.read()
        print("\n=== SAVED NOTES ===")
        print(content)

def validate_choice(choice):
    """Validate the menu choice."""
    return choice if 1 <= choice <= 3 else None

def main():
    """Run the Personal Notes Manager."""

    while True:
        print("\n=== PERSONAL NOTES MANAGER ===")
        print("1. Add New Note")
        print("2. View Saved Notes")
        print("3. Exit")
        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Enter a valid integer!")
            continue

        number = validate_choice(choice)
        if number is None:
            print("Invalid choice. Enter a number between 1 and 3.")
            continue

        if number == 1:
            text = input("Enter your note: ")
            add_note(text)
            print("Note added successfully!")

        elif number == 2:
            try:
                view_notes()

            except FileNotFoundError:
                print("No saved notes found.")

        elif number == 3:
            print("Exiting application...")
            break
