import sys
from itertools import combinations

INF = 10**9


def read_input(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    n = int(lines[0])
    graph = []

    for i in range(1, n + 1):
        row = lines[i].split()
        current = []
        for value in row:
            if value.upper() == "INF":
                current.append(INF)
            else:
                current.append(int(value))
        graph.append(current)

    return n, graph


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


def write_output(filename, min_cost, path):
    with open(filename, "w") as file:
        file.write(f"Minimum tour cost: {min_cost}\n")
        file.write("Tour: " + " -> ".join(map(str, path)) + "\n")


def main():
    if len(sys.argv) != 3:
        print("Usage: python tsp.py <input_file> <output_file>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    n, graph = read_input(input_file)
    min_cost, path = held_karp(graph)
    write_output(output_file, min_cost, path)

    print("Done.")


if __name__ == "__main__":
    main()