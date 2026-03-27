import sys


def add_matrix(A, B):
    n = len(A)
    result = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result


def subtract_matrix(A, B):
    n = len(A)
    result = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(A[i][j] - B[i][j])
        result.append(row)
    return result


def standard_multiply(A, B):
    n = len(A)
    result = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            total = 0
            for k in range(n):
                total += A[i][k] * B[k][j]
            result[i][j] = total

    return result


def split_matrix(matrix):
    n = len(matrix)
    mid = n // 2

    top_left = [row[:mid] for row in matrix[:mid]]
    top_right = [row[mid:] for row in matrix[:mid]]
    bottom_left = [row[:mid] for row in matrix[mid:]]
    bottom_right = [row[mid:] for row in matrix[mid:]]

    return top_left, top_right, bottom_left, bottom_right


def combine_matrix(C11, C12, C21, C22):
    top = [C11[i] + C12[i] for i in range(len(C11))]
    bottom = [C21[i] + C22[i] for i in range(len(C21))]
    return top + bottom


def next_power_of_two(n):
    size = 1
    while size < n:
        size *= 2
    return size


def pad_matrix(matrix, size):
    old_size = len(matrix)
    padded = [[0] * size for _ in range(size)]

    for i in range(old_size):
        for j in range(old_size):
            padded[i][j] = matrix[i][j]

    return padded


def trim_matrix(matrix, size):
    return [row[:size] for row in matrix[:size]]


def strassen(A, B):
    n = len(A)

    if n == 1:
        return [[A[0][0] * B[0][0]]]

    if n <= 2:
        return standard_multiply(A, B)

    A11, A12, A21, A22 = split_matrix(A)
    B11, B12, B21, B22 = split_matrix(B)

    M1 = strassen(add_matrix(A11, A22), add_matrix(B11, B22))
    M2 = strassen(add_matrix(A21, A22), B11)
    M3 = strassen(A11, subtract_matrix(B12, B22))
    M4 = strassen(A22, subtract_matrix(B21, B11))
    M5 = strassen(add_matrix(A11, A12), B22)
    M6 = strassen(subtract_matrix(A21, A11), add_matrix(B11, B12))
    M7 = strassen(subtract_matrix(A12, A22), add_matrix(B21, B22))

    C11 = add_matrix(subtract_matrix(add_matrix(M1, M4), M5), M7)
    C12 = add_matrix(M3, M5)
    C21 = add_matrix(M2, M4)
    C22 = add_matrix(add_matrix(subtract_matrix(M1, M2), M3), M6)

    return combine_matrix(C11, C12, C21, C22)


def read_input(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    n = int(lines[0])

    A = []
    B = []

    for i in range(1, n + 1):
        A.append(list(map(int, lines[i].split())))

    for i in range(n + 1, 2 * n + 1):
        B.append(list(map(int, lines[i].split())))

    return n, A, B


def write_output(filename, matrix):
    with open(filename, "w") as file:
        for row in matrix:
            file.write(" ".join(map(str, row)) + "\n")


def main():
    if len(sys.argv) != 3:
        print("Usage: python strassen.py <input_file> <output_file>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    n, A, B = read_input(input_file)

    size = next_power_of_two(n)
    padded_A = pad_matrix(A, size)
    padded_B = pad_matrix(B, size)

    result = strassen(padded_A, padded_B)
    result = trim_matrix(result, n)

    write_output(output_file, result)
    print("Done.")


if __name__ == "__main__":
    main()