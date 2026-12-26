"""
Movie Recommendations List Program
Author: Zachery Gunn
Date: September 24, 2025,
Version: 1.0

This program allows users to manage a list of recommended movies.
Users can add movies, display the list, and exit the program.
It uses selection and repetition structures to handle menu navigation.
"""

def main():
    # Initialize an empty list to store movie titles
    movie_list = []

    print("Welcome to the Movie Recommendations Program!\n")

    while True:
        # Display menu options
        print("Please choose one of the following options:")
        print("1. Add a movie to the list")
        print("2. Display the movie recommendations")
        print("3. Exit\n")

        # Input: Get user's menu choice
        choice = input("Enter your choice: ").strip()

        # Processing: Handle menu selection
        if choice == "1":
            # Input: Prompt for movie title
            movie = input("Enter the name of the movie: ").strip().title()

            # Check for duplicates
            if movie in movie_list:
                print(f"\n'{movie}' is already in your recommendations list.\n")
            else:
                movie_list.append(movie)
                print(f"\n'{movie}' has been added to your recommendations list.\n")

        elif choice == "2":
            # Output: Display movie list
            if not movie_list:
                print("\nNo movies in the list yet.\n")
            else:
                print("\nMovie Recommendations:")
                for index, title in enumerate(movie_list, start=1):
                    print(f"{index}. {title}")
                print()  # Add spacing after list

        elif choice == "3":
            # Exit condition
            print("\nExiting the program. Goodbye!")
            break

        else:
            # Input validation for invalid choices
            print("\nInvalid choice. Please enter 1, 2, or 3.\n")

# Run the main function
main()