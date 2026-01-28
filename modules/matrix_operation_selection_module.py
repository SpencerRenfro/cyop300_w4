"""
Docstring for modules.matrix_operation_selection_module
"""

def get_matrix_operation():
    """
    This function will take user input and return a matrix operation.
    """
    
    while True:
        print("Select a Matrix Operation from the list below: ")
        user_input = input("""
              a. Addition 
              b. Subtraction 
              c. Matrix Multiplication 
              d. Element by element multiplication 
              """).upper()
        
        match user_input:
            case "A":
                return "A"
            case "B":
                return "B"
            case "C":
                return "C"
            case "D":
                return "D"
            case _:
                print("Invalid entry. Please enter A, B, C, or D.")
        