# `test_generator.py`
import os
import random


def multiply_standard(A, B):
    n = len(A)
    result = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            total = 0
            for k in range(n):
                total += A[i][k] * B[k][j]
            result[i][j] = total

    return result


def write_input_file(path, A, B):
    n = len(A)
    with open(path, "w") as file:
        file.write(str(n) + "\n")
        for row in A:
            file.write(" ".join(map(str, row)) + "\n")
        for row in B:
            file.write(" ".join(map(str, row)) + "\n")


def write_output_file(path, matrix):
    with open(path, "w") as file:
        for row in matrix:
            file.write(" ".join(map(str, row)) + "\n")


def make_case(test_num, A, B, test_folder, output_folder):
    input_path = os.path.join(test_folder, f"input{test_num}.txt")
    output_path = os.path.join(output_folder, f"output{test_num}.txt")

    result = multiply_standard(A, B)

    write_input_file(input_path, A, B)
    write_output_file(output_path, result)


def random_matrix(n, low=-10, high=10):
    return [[random.randint(low, high) for _ in range(n)] for _ in range(n)]


def identity_matrix(n):
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 1
    return matrix


def zero_matrix(n):
    return [[0] * n for _ in range(n)]


def main():
    test_folder = "tests"
    output_folder = "outputs"

    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = []

    cases.append(([[5]], [[7]]))
    cases.append(([[1, 2], [3, 4]], [[5, 6], [7, 8]]))
    cases.append(([[2, 0], [1, 3]], [[4, 5], [6, 7]]))
    cases.append((identity_matrix(2), [[9, 8], [7, 6]]))
    cases.append((zero_matrix(2), [[1, 2], [3, 4]]))
    cases.append(([[1, -2], [3, 0]], [[4, 1], [-1, 2]]))
    cases.append((identity_matrix(3), [[2, 3, 4], [5, 6, 7], [8, 9, 1]]))
    cases.append((zero_matrix(3), random_matrix(3)))
    cases.append((random_matrix(3), random_matrix(3)))
    cases.append((random_matrix(4), random_matrix(4)))
    cases.append((random_matrix(4), random_matrix(4)))
    cases.append((random_matrix(5), random_matrix(5)))

    for i, (A, B) in enumerate(cases, start=1):
        make_case(i, A, B, test_folder, output_folder)

    print("Problem 2 test files created.")


if __name__ == "__main__":
    main()