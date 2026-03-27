
import os
import random
from itertools import combinations

INF = 10**9


def held_karp(graph):
    n = len(graph)

    dp = {}
    parent = {}

    for k in range(1, n):
        dp[(1 << k, k)] = graph[0][k]
        parent[(1 << k, k)] = 0

    for subset_size in range(2, n):
        for subset in combinations(range(1, n), subset_size):
            bits = 0
            for node in subset:
                bits |= 1 << node

            for j in subset:
                prev_bits = bits & ~(1 << j)
                best_cost = INF
                best_prev = -1

                for k in subset:
                    if k == j:
                        continue

                    current_cost = dp[(prev_bits, k)] + graph[k][j]
                    if current_cost < best_cost:
                        best_cost = current_cost
                        best_prev = k

                dp[(bits, j)] = best_cost
                parent[(bits, j)] = best_prev

    full_bits = 0
    for node in range(1, n):
        full_bits |= 1 << node

    min_cost = INF
    last_node = -1

    for j in range(1, n):
        current_cost = dp[(full_bits, j)] + graph[j][0]
        if current_cost < min_cost:
            min_cost = current_cost
            last_node = j

    path = [0]
    bits = full_bits
    current = last_node

    order = []
    while bits:
        order.append(current)
        prev = parent[(bits, current)]
        bits = bits & ~(1 << current)
        current = prev

    order.reverse()
    path.extend(order)
    path.append(0)

    return min_cost, path


def write_input_file(path, graph):
    n = len(graph)
    with open(path, "w") as file:
        file.write(str(n) + "\n")
        for row in graph:
            values = []
            for value in row:
                if value >= INF:
                    values.append("INF")
                else:
                    values.append(str(value))
            file.write(" ".join(values) + "\n")


def write_output_file(path, min_cost, path_nodes):
    with open(path, "w") as file:
        file.write(f"Minimum tour cost: {min_cost}\n")
        file.write("Tour: " + " -> ".join(map(str, path_nodes)) + "\n")


def make_case(test_num, graph, test_folder, output_folder):
    input_path = os.path.join(test_folder, f"input{test_num}.txt")
    output_path = os.path.join(output_folder, f"output{test_num}.txt")

    min_cost, path_nodes = held_karp(graph)

    write_input_file(input_path, graph)
    write_output_file(output_path, min_cost, path_nodes)


def random_complete_graph(n, low=1, high=30):
    graph = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if i != j:
                graph[i][j] = random.randint(low, high)

    return graph

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    test_folder = os.path.join(base_dir, "tests")
    output_folder = os.path.join(base_dir, "outputs")
    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = [
        [
            [0, 10, 15, 20],
            [10, 0, 35, 25],
            [15, 35, 0, 30],
            [20, 25, 30, 0]
        ],
        [
            [0, 5, 9],
            [5, 0, 2],
            [9, 2, 0]
        ],
        [
            [0, 12, 10, 19],
            [8, 0, 20, 6],
            [14, 18, 0, 11],
            [7, 17, 9, 0]
        ],
        [
            [0, 3, 4, 2],
            [3, 0, 6, 5],
            [4, 6, 0, 7],
            [2, 5, 7, 0]
        ],
        [
            [0, 8, 15, 6, 10],
            [8, 0, 7, 12, 9],
            [15, 7, 0, 14, 11],
            [6, 12, 14, 0, 13],
            [10, 9, 11, 13, 0]
        ]
    ]

    for _ in range(7):
        size = random.randint(4, 7)
        cases.append(random_complete_graph(size))

    for i, graph in enumerate(cases, start=1):
        make_case(i, graph, test_folder, output_folder)

    print("Problem 5 test files created.")


if __name__ == "__main__":
    main()