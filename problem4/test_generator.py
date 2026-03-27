import os
import random


def matrix_chain_order(dimensions):
    n = len(dimensions) - 1

    cost = [[0] * n for _ in range(n)]
    split = [[0] * n for _ in range(n)]

    for chain_length in range(2, n + 1):
        for i in range(n - chain_length + 1):
            j = i + chain_length - 1
            cost[i][j] = float("inf")

            for k in range(i, j):
                current = (
                    cost[i][k]
                    + cost[k + 1][j]
                    + dimensions[i] * dimensions[k + 1] * dimensions[j + 1]
                )

                if current < cost[i][j]:
                    cost[i][j] = current
                    split[i][j] = k

    return cost, split


def build_parenthesization(split, i, j):
    if i == j:
        return f"A{i + 1}"

    k = split[i][j]
    left = build_parenthesization(split, i, k)
    right = build_parenthesization(split, k + 1, j)
    return f"({left} x {right})"


def write_input_file(path, dimensions):
    n = len(dimensions) - 1
    with open(path, "w") as file:
        file.write(str(n) + "\n")
        file.write(" ".join(map(str, dimensions)) + "\n")


def write_output_file(path, min_cost, order):
    with open(path, "w") as file:
        file.write(f"Minimum number of multiplications: {min_cost}\n")
        file.write(f"Optimal parenthesization: {order}\n")


def make_case(test_num, dimensions, test_folder, output_folder):
    input_path = os.path.join(test_folder, f"input{test_num}.txt")
    output_path = os.path.join(output_folder, f"output{test_num}.txt")

    n = len(dimensions) - 1
    cost, split = matrix_chain_order(dimensions)
    min_cost = cost[0][n - 1]
    order = build_parenthesization(split, 0, n - 1)

    write_input_file(input_path, dimensions)
    write_output_file(output_path, min_cost, order)


def random_dimensions(num_matrices, low=2, high=50):
    return [random.randint(low, high) for _ in range(num_matrices + 1)]


def main():
    test_folder = "tests"
    output_folder = "outputs"

    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = [
        [30, 35, 15, 5, 10, 20, 25],
        [10, 20, 30],
        [5, 10, 3, 12, 5, 50, 6],
        [40, 20, 30, 10, 30],
        [10, 30, 5, 60],
        [3, 5, 2, 6, 4],
        [8, 4, 6, 2],
        [15, 25, 5, 10, 20],
        [6, 7, 8, 9, 10],
        [50, 10, 40, 30, 5]
    ]

    for _ in range(5):
        num_matrices = random.randint(3, 7)
        cases.append(random_dimensions(num_matrices))

    for i, dimensions in enumerate(cases, start=1):
        make_case(i, dimensions, test_folder, output_folder)

    print("Problem 4 test files created.")


if __name__ == "__main__":
    main()