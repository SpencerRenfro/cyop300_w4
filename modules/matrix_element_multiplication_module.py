"""
Docstring for modules.matrix_element_multiplication_module
"""

import numpy as np

def multiply_matrices_element_by_element(matrix1, matrix2):
    """
    This function will take two matrices and multiply them element by element.
    """
    a = np.array(matrix1)
    b = np.array(matrix2)

    result = a * b   # element-by-element multiplication

    return result.tolist()
