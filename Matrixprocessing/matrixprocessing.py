def convert_number(text):
    try:
        return int(text)
    except ValueError:
        return float(text)


def read_matrix(input_hint_size, input_hint_matrix):
    rows, cols = input(input_hint_size).split()
    rows = int(rows)
    cols = int(cols)
    print(input_hint_matrix)
    matrix = []
    for i in range(rows):
        row = []
        for number in input("> ").split():
            row.append(convert_number(number))
        matrix.append(row)
    return rows, cols, matrix


def add_matrices(rows_a, cols_a, matrix_a, rows_b, cols_b, matrix_b):
    if rows_a != rows_b or cols_a != cols_b:
        return None
    result = []
    for i in range(rows_a):
        row = []
        for j in range(cols_a):
            row.append(matrix_a[i][j] + matrix_b[i][j])
        result.append(row)
    return result


def multiply_by_constant(rows, cols, matrix, constant):
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(matrix[i][j] * constant)
        result.append(row)
    return result


def multiply_matrices(rows_a, cols_a, matrix_a, rows_b, cols_b, matrix_b):
    if cols_a != rows_b:
        return None
    result = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            total = 0
            for k in range(cols_a):
                total += matrix_a[i][k] * matrix_b[k][j]
            row.append(total)
        result.append(row)
    return result


def transpose_main(rows, cols, matrix):
    result = []
    for i in range(cols):
        row = []
        for j in range(rows):
            row.append(matrix[j][i])
        result.append(row)
    return result


def transpose_side(rows, cols, matrix):
    result = []
    for i in range(cols):
        row = []
        for j in range(rows):
            row.append(matrix[rows - 1 - j][cols - 1 - i])
        result.append(row)
    return result


def transpose_vertical(rows, cols, matrix):
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(matrix[i][cols - 1 - j])
        result.append(row)
    return result


def transpose_horizontal(rows, cols, matrix):
    result = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(matrix[rows - 1 - i][j])
        result.append(row)
    return result


def get_minor(matrix, size, skip_row, skip_col):
    minor = []
    for i in range(size):
        if i != skip_row:
            row = []
            for j in range(size):
                if j != skip_col:
                    row.append(matrix[i][j])
            minor.append(row)
    return minor


def determinant(matrix, size):
    if size == 1:
        return matrix[0][0]
    if size == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    total = 0
    for col in range(size):
        minor = get_minor(matrix, size, 0, col)
        sign = (-1) ** col
        total += sign * matrix[0][col] * determinant(minor, size - 1)
    return total


def calculate_determinant(rows, cols, matrix):
    if rows != cols:
        return None
    return determinant(matrix, rows)


def inverse_matrix(size, matrix, det):
    if size == 1:
        return [[1 / matrix[0][0]]]
    result = []
    for i in range(size):
        row = []
        for j in range(size):
            minor = get_minor(matrix, size, j, i)
            cofactor = (-1) ** (i + j) * determinant(minor, size - 1)
            row.append(cofactor / det)
        result.append(row)
    return result


def cut_number(number):
    cut = int(round(number * 100, 6)) / 100
    if cut == int(cut):
        return int(cut)
    return cut


def cut_matrix(matrix):
    result = []
    for row in matrix:
        new_row = []
        for number in row:
            new_row.append(cut_number(number))
        result.append(new_row)
    return result


def print_result(result):
    if result is None:
        print("The operation cannot be performed.")
    else:
        print("The result is:")
        for row in result:
            print(*row, sep="\t")


def print_number_result(result):
    if result is None:
        print("The operation cannot be performed.")
    else:
        print("The result is:")
        print(result)


while True:
    print("1. Add matrices")
    print("2. Multiply matrix by a constant")
    print("3. Multiply matrices")
    print("4. Transpose matrix")
    print("5. Calculate a determinant")
    print("6. Inverse matrix")
    print("0. Exit")
    choice = input("Your choice: > ")

    if choice == "0":
        break
    elif choice == "1":
        rows_a, cols_a, matrix_a = read_matrix("Enter size of first matrix: > ", "Enter first matrix:")
        rows_b, cols_b, matrix_b = read_matrix("Enter size of second matrix: > ", "Enter second matrix:")
        print_result(add_matrices(rows_a, cols_a, matrix_a, rows_b, cols_b, matrix_b))
    elif choice == "2":
        rows, cols, matrix = read_matrix("Enter size of matrix: > ", "Enter matrix:")
        constant = convert_number(input("Enter constant: > "))
        print_result(multiply_by_constant(rows, cols, matrix, constant))
    elif choice == "3":
        rows_a, cols_a, matrix_a = read_matrix("Enter size of first matrix: > ", "Enter first matrix:")
        rows_b, cols_b, matrix_b = read_matrix("Enter size of second matrix: > ", "Enter second matrix:")
        print_result(multiply_matrices(rows_a, cols_a, matrix_a, rows_b, cols_b, matrix_b))
    elif choice == "4":
        print("1. Main diagonal")
        print("2. Side diagonal")
        print("3. Vertical line")
        print("4. Horizontal line")
        transpose_choice = input("Your choice: > ")
        rows, cols, matrix = read_matrix("Enter matrix size: > ", "Enter matrix:")
        if transpose_choice == "1":
            print_result(transpose_main(rows, cols, matrix))
        elif transpose_choice == "2":
            print_result(transpose_side(rows, cols, matrix))
        elif transpose_choice == "3":
            print_result(transpose_vertical(rows, cols, matrix))
        elif transpose_choice == "4":
            print_result(transpose_horizontal(rows, cols, matrix))
    elif choice == "5":
        rows, cols, matrix = read_matrix("Enter matrix size: > ", "Enter matrix:")
        print_number_result(calculate_determinant(rows, cols, matrix))
    elif choice == "6":
        rows, cols, matrix = read_matrix("Enter matrix size: > ", "Enter matrix:")
        if rows != cols:
            print("The operation cannot be performed.")
        else:
            det = determinant(matrix, rows)
            if det == 0:
                print("This matrix doesn't have an inverse.")
            else:
                print_result(cut_matrix(inverse_matrix(rows, matrix, det)))
