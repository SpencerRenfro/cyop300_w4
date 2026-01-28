"""
Python Matrix Application
Author: Spencer Renfro
Date: 1-27-2025

This application will allow the user to enter two 3x3 matrices and perform various operations on them.

"""

import numpy as np

from modules import (
    matrix_operation_selection_module,
    phone_number_module,
    zipcode_module,
    get_matrix_module,
    matrix_addition_module,
    matrix_subtraction_module,
    matrix_multiplication_module,
    matrix_element_multiplication_module,
)
def prompt_yes_no(message):
    """
    Prompts user with a Y/N question until valid input is entered.
    Returns True for Y, False for N.
    """
    user_input = input(message).strip().lower()

    if user_input == "y":
        return True
    if user_input == "n":
        return False

    print("Invalid entry. Please enter Y or N.") 
    return None


def transpose_mean(matrix_one, matrix_two):
    """
    This function will take two matrices and find the transpose of the sum of the two matrices.
    It will then find the mean of each row and column.
    """
    a = np.array(matrix_one)
    b = np.array(matrix_two)

    transpose = np.transpose(a + b)
    print("The Transpose is: \n", transpose)
    print("The row and column mean values of the results are: \n")
    print("Column: ", np.mean(transpose, axis=0))
    print("Row: ", np.mean(transpose, axis=1))
    
    

    return transpose.tolist()

def main():
    """
    This is the main function of the program.
    It will run the program.
    """
    print("***************** Welcome to the Python Matrix Application ***********")

    while True:
        print("Do you want to play the Matrix Game?")
        play = prompt_yes_no("Enter Y for yes or N for no: ")

        if play is None:
            continue

        if not play:
            print("*********** Thanks for playing Python Numpy *************** ")
            return

        #get phone number
        phone_number = phone_number_module.main()
        # get zipcode
        zipcode = zipcode_module.main()
        #enter matrix
        print("Enter your first 3x3 matrix: ")
        matrix1 = get_matrix_module.get_matrix()
        print("you first matrix is: ", matrix1)
        print("Enter your second 3x3 matrix: ")
        matrix2 = get_matrix_module.get_matrix()
        print("you second matrix is: ", matrix2)
        matrix_operation_user_input = matrix_operation_selection_module.get_matrix_operation()
        
        match matrix_operation_user_input:
            case "A":
                print("You selected Addition. The results are: ")
                print(matrix_addition_module.add_matrices(matrix1, matrix2))
            case "B":
                print("You selected Subtraction. The results are: ")
                print(matrix_subtraction_module.subtract_matrices(matrix1, matrix2))
            case "C":
                print("You selected MatrixMultiplication. The results are: ")
                print(matrix_multiplication_module.multiply_matrices(matrix1, matrix2))
            case "D":
                print("You selected Element by element multiplication")
                print(matrix_element_multiplication_module.multiply_matrices_element_by_element(matrix1, matrix2))
                
        transpose_mean(matrix1, matrix2)


        # If yes, the while True naturally loops back to the top


if __name__ == "__main__":
    main()
