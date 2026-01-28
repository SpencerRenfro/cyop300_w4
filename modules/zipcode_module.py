def get_zipcode():
    zipcode = input("Enter your zipcode+4 (xxxxx-xxxx) :")
    
    return zipcode

def validate_zipcode(zipcode):
    if len(zipcode) != 10:
        return False

    for i in range(len(zipcode)):
        if i == 5:
            if zipcode[i] != '-':
                return False
        else: 
            if not zipcode[i].isdigit():
                return False

    return True

def main():
    while True:
        zipcode = get_zipcode()
        if validate_zipcode(zipcode):
            print("Valid zipcode.")
        else:
            print("Your zipcode is not in correct format. Please renter: ")
            continue
        return zipcode

if __name__ == "__main__":
    main()