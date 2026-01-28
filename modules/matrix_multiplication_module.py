import numpy as np

def multiply_matrices(matrix1, matrix2):
    a = np.array(matrix1)
    b = np.array(matrix2)

    result = np.matmul(a, b)

    return result.tolist()
