import sys
from pathlib import Path
from typing import Any, List, Dict

def get_graph(input_data: str) -> Dict[int, List[int]]:
    graph: Dict[int, List[int]] = {}
    for line in input_data.splitlines():
        vertex, adjacent_vertices = int(line.split('-')[0]), [int(adjacent_vertex) for adjacent_vertex in line.split('-')[1].split(',')]
        print(vertex, adjacent_vertices)
        graph[vertex] = list(set(graph.get(vertex, []) + adjacent_vertices))
        
        for adjacent_vertex in adjacent_vertices:
            graph[adjacent_vertex] = list(set(graph.get(adjacent_vertex, []) + [vertex]))

    return graph


def delete_vertex_from(graph: Dict[int, List[int]], vertex_to_delete: int) -> None:
    print("before: ", graph, "tdl: ", vertex_to_delete)
    adjacent_to_deleted: List[int] = graph.pop(vertex_to_delete)
    print(adjacent_to_deleted)
    for adjacent_vertices in adjacent_to_deleted:
        print("\t", graph[adjacent_vertices])
        graph[adjacent_vertices].remove(vertex_to_delete)


def prune_below_degree(graph: Dict[int, List[int]], min_degree: int) -> Dict[int, List[int]]:
    new_graph: Dict[int, List[int]] = graph.copy()
    for vertex in new_graph.keys():
        adjacent_vertices = new_graph[vertex]
        if len(adjacent_vertices) >= min_degree:
            continue
        delete_vertex_from(graph, vertex)
        
    return new_graph


def solve(input_data: str) -> Any:
    graph: Dict[int, List[int]] = get_graph(input_data)
    while len(graph) > 1:
        graph = prune_below_degree(graph, 4)
        
    return graph.keys()[0]


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
