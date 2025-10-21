from typing import List, Optional, Tuple
import argparse
import sys
from collections import deque
from Graph import Graph

def HamiltonianPathBitmask(p_graph: Graph) -> Optional[List[int]]:
    v_temporaryGraph = p_graph.n
    if v_temporaryGraph == 0:
        return []
    if v_temporaryGraph == 1:
        return [0]
    
    FULL = (1 << v_temporaryGraph) - 1
    v_dp = [dict() for _ in range(1 << v_temporaryGraph)]

    for v_loop in range(v_temporaryGraph):
        v_dp[1 << v_loop][v_loop] = -1

    for v_mask in range(1 << v_temporaryGraph):
        for v_loop in list(v_dp[v_mask].keys()):
            for v_rangeInGraph in range(v_temporaryGraph):
                if v_mask & (1 << v_rangeInGraph):
                    continue
                if p_graph.v_adj[v_loop][v_rangeInGraph]:
                    v_mask2 = v_mask | (1 << v_rangeInGraph)
                    if v_rangeInGraph not in v_dp[v_mask2]:
                        v_dp[v_mask2][v_rangeInGraph] = v_loop
                        if v_mask2 == FULL:
                            return ReconstructFromDp(v_dp, FULL, v_rangeInGraph)
    return None


def ReconstructFromDp(p_dp, p_mask: int, p_end: int) -> List[int]:
    v_path = []
    v_temporaryEnd = p_end
    v_temporaryMask = p_mask
    while v_temporaryEnd != -1:
        v_path.append(v_temporaryEnd)
        v_prev = p_dp[v_temporaryMask][v_temporaryEnd]
        if v_prev == -1:
            break
        v_temporaryMask = v_temporaryMask ^ (1 << v_temporaryEnd)
        v_temporaryEnd = v_prev
    return list(reversed(v_path))

def HamiltonianPathBacktracking(p_graph: Graph) -> Optional[List[int]]:
    p_temporaryGraph = p_graph.n
    if p_temporaryGraph == 0:
        return []
    if p_temporaryGraph == 1:
        return [0]

    v_visited = [False] * p_temporaryGraph
    v_path = []

    v_starts = list(range(p_temporaryGraph))
    v_starts.sort(key=lambda x: -len(p_graph.neighbors[x]))

    sys.setrecursionlimit(10000)

    def dfs(u: int, v_depth: int) -> bool:
        v_visited[u] = True
        v_path.append(u)
        if v_depth == p_temporaryGraph:
            return True
        v_nbrs = [v for v in p_graph.neighbors[u] if not v_visited[v]]
        v_nbrs.sort(key=lambda x: len([w for w in p_graph.neighbors[x] if not v_visited[w]]))
        for v in v_nbrs:
            if not v_visited[v]:
                if dfs(v, v_depth + 1):
                    return True
        v_visited[u] = False
        v_path.pop()
        return False

    for v_start in v_starts:
        if p_temporaryGraph > 1 and len(p_graph.neighbors[v_start]) == 0:
            continue
        for i in range(p_temporaryGraph):
            v_visited[i] = False
        v_path.clear()
        if dfs(v_start, 1):
            return v_path.copy()
    return None

def parse_edges_from_string(v_string: str) -> List[Tuple[int, int]]:
    v_pairs = [v_seg.strip() for v_seg in v_string.split(',') if v_seg.strip()]
    v_edges = []
    for p_pair in v_pairs:
        v_parts = p_pair.split()
        if len(v_parts) < 2:
            raise ValueError(f"invalid edge pair: {p_pair}")
        v_part0 = int(v_parts[0])
        v_part1 = int(v_parts[1])
        v_edges.append((v_part0, v_part1))
    return v_edges


def read_edge_list_file(p_path: str) -> List[Tuple[int, int]]:
    p_edges = []
    with open(p_path, 'r', encoding='utf-8') as v_path:
        for v_line in v_path:
            v_line = v_line.strip()
            if not v_line or v_line.startswith('#'):
                continue
            v_parts = v_line.split()
            if len(v_parts) < 2:
                continue
            v_part0, v_part1 = int(v_parts[0]), int(v_parts[1])
            p_edges.append((v_part0, v_part1))
    return p_edges

def main(argv=None):
    p = argparse.ArgumentParser(description='Encontrar Caminho Hamiltoniano em grafo (dirigido/nao-dirigido)')
    p.add_argument('--n', type=int, required=True, help='numero de vertices (rotulados 0..n-1)')
    p.add_argument('--edges', type=str, default=None, help='lista de arestas: "u v,u v,..."')
    p.add_argument('--edge-list', type=str, default=None, help='arquivo com lista de arestas (u v por linha)')
    p.add_argument('--directed', action='store_true', help='tratar grafo como dirigido')
    p.add_argument('--method', type=str, choices=['bitmask', 'backtrack', 'auto'], default='auto', help='metodo para buscar (auto usa bitmask se n<=20)')
    v_args = p.parse_args(argv)

    v_edges = []
    if v_args.edges:
        v_edges = parse_edges_from_string(v_args.edges)
    elif v_args.edge_list:
        v_edges = read_edge_list_file(v_args.edge_list)
    else:
        print('Forneca arestas via --edges ou --edge-list', file=sys.stderr)
        sys.exit(1)

    v_graph = Graph.from_edge_list(v_args.n, v_edges, directed=v_args.directed)

    v_method = v_args.method
    if v_method == 'auto':
        if v_args.n <= 20:
            v_method = 'bitmask'
        else:
            v_method = 'backtrack'

    if v_method == 'bitmask':
        v_path = HamiltonianPathBitmask(v_graph)
    else:
        v_path = HamiltonianPathBacktracking(v_graph)

    if v_path is None:
        print('Nao existe caminho Hamiltoniano que visite todos os vertices exatamente uma vez.')
        sys.exit(0)
    else:
        print('Hamiltonian path encontrada:')
        print(' '.join(map(str, v_path)))


if __name__ == '__main__':
    main()
