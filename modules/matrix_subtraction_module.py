"""
Docstring for modules.matrix_subtraction_module
"""

def subtract_matrices(matrix1, matrix2):
    """
    This function will take two matrices and subtract them.
    """
    result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

    for i in range(3):
        for j in range(3):
            result[i][j] = matrix1[i][j] - matrix2[i][j]

    return result