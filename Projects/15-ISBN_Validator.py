
def calculate_check_digit_10(isbn):
    total = 0
    for i in range(9):
        total += int(isbn[i]) * (10 - i)
    remainder = total % 11
    check_digit = 11 - remainder
    if check_digit == 10:
        return 'X'
    elif check_digit == 11:
        return '0'
    else:
        return str(check_digit)

def calculate_check_digit_13(isbn):
    total = 0
    for i in range(12):
        multiplier = 1 if i % 2 == 0 else 3
        total += int(isbn[i]) * multiplier
    remainder = total % 10
    check_digit = (10 - remainder) % 10
    return str(check_digit)

def validate_isbn():
    try:
        user_input = input("Enter ISBN and length: ")
        
        if ',' not in user_input:
            print("Enter comma-separated values.")
            return

        parts = user_input.split(',')
        isbn = parts[0].strip()
        length_str = parts[1].strip()

        try:
            length = int(length_str)
        except ValueError:
            print("Length must be a number.")
            return

        if length not in (10, 13):
            print("Length should be 10 or 13.")
            return

        if len(isbn) != length:
            if length == 10:
                print("ISBN-10 code should be 10 digits long.")
            else:
                print("ISBN-13 code should be 13 digits long.")
            return

        main_digits_len = 9 if length == 10 else 12
        
        try:
            for i in range(main_digits_len):
                if not isbn[i].isdigit():
                    raise ValueError("Invalid character")
            
            if length == 10 and not (isbn[9].isdigit() or isbn[9] == 'X'):
                raise ValueError("Invalid character")
            
            if length == 13 and not isbn[12].isdigit():
                raise ValueError("Invalid character")
                
        except ValueError:
            print("Invalid character was found.")
            return

        if length == 10:
            expected_check = calculate_check_digit_10(isbn)
            if isbn[-1] == expected_check:
                print("Valid ISBN Code.")
            else:
                print("Invalid ISBN Code.")
        elif length == 13:
            expected_check = calculate_check_digit_13(isbn)
            if isbn[-1] == expected_check:
                print("Valid ISBN Code.")
            else:
                print("Invalid ISBN Code.")

    except IndexError:
        print("Enter comma-separated values.")

def main():
    validate_isbn()

# main()

