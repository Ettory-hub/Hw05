import sys

class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1

        return True


def read_input(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]

    first = lines[0].split()
    n = int(first[0])
    m = int(first[1])

    edges = []
    for i in range(1, m + 1):
        u, v, w = map(int, lines[i].split())
        edges.append((u, v, w))

    return n, edges


def build_adj_list(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    return adj


def prim_mst(n, edges):
    adj = build_adj_list(n, edges)
    visited = [False] * n
    mst_edges = []
    total_weight = 0

    visited[0] = True

    while len(mst_edges) < n - 1:
        best_edge = None
        best_weight = float("inf")

        for u in range(n):
            if visited[u]:
                for v, w in adj[u]:
                    if not visited[v] and w < best_weight:
                        best_weight = w
                        best_edge = (u, v, w)

        if best_edge is None:
            break

        u, v, w = best_edge
        visited[v] = True
        mst_edges.append(best_edge)
        total_weight += w

    return total_weight, mst_edges


def kruskal_mst(n, edges):
    sorted_edges = sorted(edges, key=lambda x: x[2])
    ds = DisjointSet(n)

    mst_edges = []
    total_weight = 0

    for u, v, w in sorted_edges:
        if ds.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w

        if len(mst_edges) == n - 1:
            break

    return total_weight, mst_edges


def write_output(filename, algorithm, total_weight, mst_edges):
    with open(filename, "w") as file:
        file.write(f"Algorithm: {algorithm}\n")
        file.write(f"Total weight: {total_weight}\n")
        file.write("Edges in MST:\n")
        for u, v, w in mst_edges:
            file.write(f"{u} {v} {w}\n")


def main():
    if len(sys.argv) != 4:
        print("Usage: python mst.py <algorithm> <input_file> <output_file>")
        return

    algorithm = sys.argv[1].lower()
    input_file = sys.argv[2]
    output_file = sys.argv[3]

    n, edges = read_input(input_file)

    if algorithm == "prim":
        total_weight, mst_edges = prim_mst(n, edges)
    elif algorithm == "kruskal":
        total_weight, mst_edges = kruskal_mst(n, edges)
    else:
        print("Invalid algorithm. Use prim or kruskal.")
        return

    write_output(output_file, algorithm, total_weight, mst_edges)
    print("Done.")


if __name__ == "__main__":
    main()