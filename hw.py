def check_age():
    user_input = input("Please enter your age: ")
    try:
        age = int(user_input)
        if age < 0:
            print("Age cannot be negative.")
        else:
            print(f"Your age is: {age}")
            if age%2==0:
                print("Your age is even.")
            else:
                print("Your age is odd.")
    except ValueError:
        print("Invalid input. Please enter a valid number for age.")
check_age()