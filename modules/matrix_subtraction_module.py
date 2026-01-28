def subtract_matrices(matrix1, matrix2):
    result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

    for i in range(3):
        for j in range(3):
            result[i][j] = matrix1[i][j] - matrix2[i][j]

    return result