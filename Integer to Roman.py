from itertools import count


def int_to_roman(num: int) -> str:
    # Mapping values to symbols in descending order
    # List of tuples with Roman symbols and their values
    val_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]
    
    result = ""
    for value, symbol in val_map:
        # Determine or check how many times the symbol fits into the current number
        # Use floor division to find how many times the symbol fits
        count, num = divmod(num, value) or (num // value, num % value)
        result += symbol * count
        # Update the remaining number using modulo
        num %= value # Keep the remainder for the next iteration
    return result

# Get input from user and display result
if __name__ == "__main__":
    try:
        user_input = int(input("Enter an integer or a whole number to convert: "))
        if 1 <= user_input <= 1000000000:
            print(f"Roman Numeral: {int_to_roman(user_input)}")
        else:
            print("Please enter a number between 1 and 1000000000.")
    except ValueError:
        print("Invalid input. Please enter a valid integer or whole number.")
