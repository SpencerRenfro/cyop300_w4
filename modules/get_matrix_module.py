def get_matrix():
    matrix = []

    for i in range(3):
        row = []
        for j in range(3):
            value = int(input(f"Enter value for [{i}][{j}]: "))
            row.append(value)
        matrix.append(row)

    print(matrix)
    return matrix


