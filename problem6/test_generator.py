
import os
import random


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


def write_input_file(path, n, edges):
    with open(path, "w") as file:
        file.write(f"{n} {len(edges)}\n")
        for u, v, w in edges:
            file.write(f"{u} {v} {w}\n")


def write_output_file(path, algorithm, total_weight, mst_edges):
    with open(path, "w") as file:
        file.write(f"Algorithm: {algorithm}\n")
        file.write(f"Total weight: {total_weight}\n")
        file.write("Edges in MST:\n")
        for u, v, w in mst_edges:
            file.write(f"{u} {v} {w}\n")


def make_case(test_num, n, edges, test_folder, output_folder):
    input_path = os.path.join(test_folder, f"input{test_num}.txt")
    prim_output = os.path.join(output_folder, f"output{test_num}_prim.txt")
    kruskal_output = os.path.join(output_folder, f"output{test_num}_kruskal.txt")

    write_input_file(input_path, n, edges)

    prim_weight, prim_edges = prim_mst(n, edges)
    kruskal_weight, kruskal_edges = kruskal_mst(n, edges)

    write_output_file(prim_output, "prim", prim_weight, prim_edges)
    write_output_file(kruskal_output, "kruskal", kruskal_weight, kruskal_edges)


def random_connected_graph(n, extra_edges=0, low=1, high=30):
    edges = []
    used = set()

    for v in range(1, n):
        u = random.randint(0, v - 1)
        w = random.randint(low, high)
        edges.append((u, v, w))
        used.add((min(u, v), max(u, v)))

    target_edges = (n - 1) + extra_edges

    while len(edges) < target_edges:
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)

        if u == v:
            continue

        key = (min(u, v), max(u, v))
        if key in used:
            continue

        w = random.randint(low, high)
        edges.append((u, v, w))
        used.add(key)

    return edges


def main():
    test_folder = "tests"
    output_folder = "outputs"

    os.makedirs(test_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    cases = [
        (4, [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)]),
        (5, [(0, 1, 2), (1, 2, 3), (2, 3, 1), (3, 4, 4), (0, 4, 7), (1, 4, 5)]),
        (3, [(0, 1, 8), (1, 2, 2), (0, 2, 10)]),
        (6, [(0, 1, 3), (0, 2, 1), (1, 2, 7), (1, 3, 5), (2, 4, 4), (3, 4, 2), (3, 5, 6), (4, 5, 8)]),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 10)])
    ]

    for _ in range(7):
        n = random.randint(5, 10)
        extra_edges = random.randint(2, n + 3)
        edges = random_connected_graph(n, extra_edges)
        cases.append((n, edges))

    for i, (n, edges) in enumerate(cases, start=1):
        make_case(i, n, edges, test_folder, output_folder)

    print("Problem 6 test files created.")
    print("Both Prim and Kruskal expected outputs were generated.")


if __name__ == "__main__":
    main()