def find_even(number):
    if number % 2 == 0:
        print(number)
        return number
    else:
        print("NONE")

# Example tests:
find_even(4)  # Output: 4
find_even(5)  # Output: NONE
find_even(1)
find_even(1,3,5,7,9)
