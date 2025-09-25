def check_odd_even(num):
    """Check if a number is odd or even."""
    # Use modulus operator to determine odd or even
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def check_pos_neg(num):
    """Check if a number is positive, negative, or zero."""
    # Compare number to zero
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

def calculate_square(num):
    """Return the square of the number."""
     # Square is number multiplied by itself
    return num ** 2

def calculate_cube(num):
    """Return the cube of the number."""
    # Cube is number multiplied by itself twice
    return num ** 3

def main():
    """Main function to run the number analysis program."""
    # Read input from the user
    num = float(input("Enter a number: "))

# Determine odd/even and positive/negative/zero
    odd_even = check_odd_even(num)
    pos_neg = check_pos_neg(num)

# Calculate square and cube
    square = calculate_square(num)
    cube = calculate_cube(num)

# Print results
    print(f"The number is {odd_even} and {pos_neg}.")
    print(f"Square of the number: {square}")
    print(f"Cube of the number: {cube}")

#Run the program
if __name__ == "__main__":
    main()