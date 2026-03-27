
import os
import random

INF = 10**9


def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] < INF and dist[k][j] < INF:
                    new_dist = dist[i][k] + dist[k][j]
                    if new_dist < dist[i][j]:
                        dist[i][j] = new_dist

    return dist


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


def write_output_file(path, graph):
    with open(path, "w") as file:
        for row in graph:
            values = []
            for value in row:
                if value >= INF:
                    values.append("INF")
                else:
                    values.append(str(value))
            file.write(" ".join(values) + "\n")


def make_case(test_num, graph, test_folder, output_folder):
    input_path = os.path.join(test_folder, f"input{test_num}.txt")
    output_path = os.path.join(output_folder, f"output{test_num}.txt")

    result = floyd_warshall(graph)

    write_input_file(input_path, graph)
    write_output_file(output_path, result)


def random_graph(n, edge_chance=0.6, low=1, high=15):
    graph = [[INF] * n for _ in range(n)]

    for i in range(n):
        graph[i][i] = 0

    for i in range(n):
        for j in range(n):
            if i != j and random.random() < edge_chance:
                graph[i][j] = random.randint(low, high)

    return graph


def main():
    test_folder = "tests"
    output_folder = "outputs"

    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = []

    cases.append([
        [0, 3, INF, 7],
        [8, 0, 2, INF],
        [5, INF, 0, 1],
        [2, INF, INF, 0]
    ])

    cases.append([
        [0, 1, 4],
        [INF, 0, 2],
        [INF, INF, 0]
    ])

    cases.append([
        [0, INF, 5],
        [2, 0, INF],
        [INF, 1, 0]
    ])

    cases.append([
        [0, 2, INF, INF],
        [INF, 0, 3, INF],
        [INF, INF, 0, 1],
        [4, INF, INF, 0]
    ])

    cases.append([
        [0, INF, INF],
        [INF, 0, INF],
        [INF, INF, 0]
    ])

    cases.append([
        [0, 6, 2, INF],
        [INF, 0, 3, 1],
        [INF, INF, 0, 5],
        [INF, INF, INF, 0]
    ])

    cases.append(random_graph(4))
    cases.append(random_graph(5))
    cases.append(random_graph(6))
    cases.append(random_graph(7))
    cases.append(random_graph(8))
    cases.append(random_graph(5, edge_chance=0.3))

    for i, graph in enumerate(cases, start=1):
        make_case(i, graph, test_folder, output_folder)

    print("Problem 3 test files created.")


if __name__ == "__main__":
    main()