import sys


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


def read_input(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    n = int(lines[0])
    dimensions = list(map(int, lines[1].split()))

    return n, dimensions


def write_output(filename, min_cost, order):
    with open(filename, "w") as file:
        file.write(f"Minimum number of multiplications: {min_cost}\n")
        file.write(f"Optimal parenthesization: {order}\n")


def main():
    if len(sys.argv) != 3:
        print("Usage: python chain_matrix.py <input_file> <output_file>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    n, dimensions = read_input(input_file)

    if len(dimensions) != n + 1:
        print("Invalid input: expected n+1 dimensions.")
        return

    cost, split = matrix_chain_order(dimensions)
    min_cost = cost[0][n - 1]
    order = build_parenthesization(split, 0, n - 1)

    write_output(output_file, min_cost, order)
    print("Done.")


if __name__ == "__main__":
    main()