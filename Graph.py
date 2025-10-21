class Graph:
    def __init__(self, n: int, directed: bool = False):
        self.n = n
        self.directed = directed
        self.v_adj = [[False] * n for _ in range(n)]
        self.neighbors = [[] for _ in range(n)]

    def add_edge(self, u: int, v: int):
        if not (0 <= u < self.n and 0 <= v < self.n):
            raise ValueError("vertex index out of range")
        self.v_adj[u][v] = True
        self.neighbors[u].append(v)
        if not self.directed:
            self.v_adj[v][u] = True
            self.neighbors[v].append(u)

    @staticmethod
    def from_edge_list(n: int, edges: list[tuple[int, int]], directed: bool = False) -> 'Graph':
        g = Graph(n, directed=directed)
        for u, v in edges:
            g.add_edge(u, v)
        return g