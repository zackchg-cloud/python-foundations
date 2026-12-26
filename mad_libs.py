"""
Mad Libs Story Generator
Author: Zack Gunn
Date: September-18-2025
Version: 1.0

This program prompts the user for various words and numbers,
then uses those inputs to generate a fun Mad Libs story.
The user can play multiple rounds, and all inputs are cleaned
and validated before use.
"""

# Function to safely get an integer input with error handling
def get_integer(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            return value
        except ValueError:
            print("Please enter a valid number.")

# Main loop to allow multiple rounds
while True:
    print("\nWelcome to Mad Libs!")

    # 🟨 INPUT SECTION
    name = input("Enter Your Name: ").strip()
    verb1 = input("Enter a verb: ").strip()
    verb2 = input("Enter another verb: ").strip()
    noun1 = input("Enter a noun: ").strip()
    noun2 = input("Enter another noun: ").strip()
    adjective1 = input("Enter an adjective: ").strip()
    adjective2 = input("Enter another adjective: ").strip()
    integer1 = get_integer("Enter a number: ")
    integer2 = get_integer("Enter another number: ")

    # 🛠️ PROCESSING SECTION
    story = f"""
    ---------------------------
    🌟 Title of the Story 🌟

    Once upon a time, in a {adjective1} land, there lived a {noun1} named {name}.
    Every morning, {name} would {verb1} to the {noun2}, where they would {verb2}
    with their best friend. It was a {adjective2} adventure that lasted {integer1} hours
    and cost {integer2} gold coins.
    """

    # 📤 OUTPUT SECTION
    print(story)

    # Ask user if they want to play again
    again = input("Would you like to create another story? (yes or no): ").strip().lower()
    if again != "yes":
        print("Thanks for playing Mad Libs! Goodbye.")
        break