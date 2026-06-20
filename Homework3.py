def square_and_separate(start, end):

    all_squares = []
    even_squares = []
    odd_squares = []

    for num in range(start, end + 1):
        square = num ** 2
        all_squares.append(square)
        
        # Check if the square is even or odd
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
            

    print(f"All square values in range: {all_squares}")
    print(f"Even square values: {even_squares}")
    print(f"Odd square values: {odd_squares}")

try:
    start_range = int(input("Enter the starting number of the range: "))
    end_range = int(input("Enter the ending number of the range: "))

    if start_range > end_range:
        print("Please ensure the starting number is less than or equal to the ending number.")
    else:
        
        square_and_separate(start_range, end_range)

except ValueError:
    print("Invalid input! Please enter whole numbers only.")