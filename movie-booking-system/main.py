movies = [
    ["Inception", "Interstellar"],
    ["Avengers:Doomsday"]
]

registered = False
selected_movie = ""

while True:
    print("\n----- Movie Website Menu -----")
    print("1. Register")
    print("2. View Movies")
    print("3. Book Movie")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter your name: ")
        registered = True
        print("Registration successful. Welcome,", name)

    elif choice == 2:
        print("Available Movies:")
        for category in movies:          # outer loop
            for movie in category:       # inner loop
                print("-", movie)

    elif choice == 3:
        if not registered:
            print("Please register before booking a movie")
        else:
            print("Select a movie:")
            for category in movies:      # outer loop
                for movie in category:   # inner loop
                    print("-", movie)

            selected_movie = input("Enter movie name: ")

            found = False
            for category in movies:
                for movie in category:
                    if selected_movie == movie:
                        found = True

            if found:
                print("Movie booked successfully:", selected_movie)
            else:
                print("Movie not available")

    elif choice == 4:
        print("Thank you for visiting the movie website")
        break

    else:
        print("Invalid choice")
