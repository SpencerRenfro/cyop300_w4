"""
Docstring for modules.matrix_multiplication_module
"""

import numpy as np

def multiply_matrices(matrix1, matrix2):
    """
    This function will take two matrices and multiply them.
    """
    a = np.array(matrix1)
    b = np.array(matrix2)

    result = np.matmul(a, b)

    return result.tolist()
