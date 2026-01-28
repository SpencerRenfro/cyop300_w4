"""
Docstring for modules.phone_number_module
"""

def get_user_phone_number():
    """
    This function will take user input and return a phone number.
    """
    phone_number = input("Enter your phone number (xxx-xxx-xxxx) : ")
    
    return phone_number

def validate_phone_number(phone):
    """
    This function will validate a phone number.
    """
    # Check overall length first
    if len(phone) != 12:
        return False

    for i in range(len(phone)):
        # Hyphens must be at positions 3 and 7
        if i == 3 or i == 7:
            if phone[i] != '-':
                return False
        else:
            # All other characters must be digits
            if not phone[i].isdigit():
                return False

    return True

def main():
    """
    This function will run the phone number module.
    """
    while True:
        phone_number = get_user_phone_number()
        if validate_phone_number(phone_number):
            print("Valid phone number.")
        else:
            print("Your phone number is not in correct format. Please renter: ")
            continue
        return phone_number

if __name__ == "__main__":
    main()