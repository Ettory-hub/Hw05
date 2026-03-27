import sys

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


def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] < INF and dist[k][j] < INF:
                    through_k = dist[i][k] + dist[k][j]
                    if through_k < dist[i][j]:
                        dist[i][j] = through_k

    return dist


def write_output(filename, dist):
    with open(filename, "w") as file:
        for row in dist:
            line = []
            for value in row:
                if value >= INF:
                    line.append("INF")
                else:
                    line.append(str(value))
            file.write(" ".join(line) + "\n")


def main():
    if len(sys.argv) != 3:
        print("Usage: python floyd.py <input_file> <output_file>")
        return

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    n, graph = read_input(input_file)
    result = floyd_warshall(graph)
    write_output(output_file, result)

    print("Done.")


if __name__ == "__main__":
    main()