import sys
from pathlib import Path
from typing import Any, List, Dict, Set
from lib.vector import Vector2
from math import pi, tau

type Graph = Dict[int, List[int]]

def get_graph(input_data: str) -> Graph:
    graph: Graph = {}
    for line in input_data.splitlines():
        vertex, adjacent_vertices = int(line.split('-')[0]), [int(adjacent_vertex) for adjacent_vertex in line.split('-')[1].split(',')]
        # print(vertex, adjacent_vertices)
        graph[vertex] = list(set(graph.get(vertex, []) + adjacent_vertices))
        
        for adjacent_vertex in adjacent_vertices:
            graph[adjacent_vertex] = list(set(graph.get(adjacent_vertex, []) + [vertex]))

    return graph


def delete_vertex_from(graph: Graph, vertex_to_delete: int) -> None:
    adjacent_to_deleted: List[int] = graph.pop(vertex_to_delete)
    for adjacent_vertex in adjacent_to_deleted:
        graph[adjacent_vertex].remove(vertex_to_delete)


def get_vertices_below_degree(graph: Graph, min_degree: int) -> List[int]:
    vertices_below_degree = []
    for vertex in graph.keys():
        degree = len(graph[vertex])
        if degree < min_degree:
            vertices_below_degree.append(vertex)
    return vertices_below_degree


def prune_below_degree(graph: Graph, min_degree: int) -> Graph:
    vertices_below_degree = get_vertices_below_degree(graph, min_degree)
    
    for vertex_to_delete in vertices_below_degree:
        delete_vertex_from(graph, vertex_to_delete)
    
    return graph


def get_path(graph: Graph, from_vertex: int, to_vertex: int) -> List[int]:
    queue: List[List[int]] = [[from_vertex]]
    seen: Set[int] = set([from_vertex])
    
    while queue:
        path = queue.pop(0)
        current_vertex = path[-1]
        
        if current_vertex == to_vertex:
            return path

        adjacent_vertices: List[int] = graph[current_vertex]
        for adjacent_vertex in adjacent_vertices:
            if adjacent_vertex in seen:
                continue
            seen.add(adjacent_vertex)
            
            extended_path = path.copy() + [adjacent_vertex]
            queue.append(extended_path)
    
    return []


def get_coordinates(graph: Graph, for_vertices: List[int], start_corner_index: int = 0) -> Dict[int, Vector2]:
    corners = get_vertices_below_degree(graph, 3) # Assume 4
    start_corner = corners[start_corner_index]
    corners.pop(start_corner_index)
    corners.insert(0, start_corner)
    origin_corner = corners[0]
    to_other_corners_paths = [get_path(graph, origin_corner, other_corner) for other_corner in corners[1:]]
    to_other_corners_paths.remove(max(to_other_corners_paths)) # Remove far corner, remaining
    close_corner_x, close_corner_y = [path[-1] for path in to_other_corners_paths]
    x_axis_vertices, y_axis_vertices = to_other_corners_paths
    print(f"Corner Vertices: {origin_corner} -> {[close_corner_x, close_corner_y]}")
    
    coordinates: Dict[int, Vector2] = {}
    for vertex in for_vertices: # Could just get 1, 2, 3 and 2026
        if len(coordinates.keys()) >= len(for_vertices):
            break
        
        if vertex in coordinates:
            continue
        
        shortest_path_to_x_axis = None
        shortest_path_length = 999999
        for to_vertex_on_x_axis in x_axis_vertices:
            path_to_x_axis = get_path(graph, vertex, to_vertex_on_x_axis)
            if len(path_to_x_axis) < shortest_path_length:
                shortest_path_length = len(path_to_x_axis)
                shortest_path_to_x_axis = path_to_x_axis
        
        x_coordinate = x_axis_vertices.index(shortest_path_to_x_axis[-1])
        while shortest_path_to_x_axis:
            vertex = shortest_path_to_x_axis.pop(0)
            if not vertex in for_vertices:
                continue
            y_coordinate = len(shortest_path_to_x_axis)
            coordinates[vertex] = Vector2(x_coordinate, y_coordinate)
    
    return coordinates


def solve(input_data: str) -> Any:
    graph: Graph = get_graph(input_data)
    search_id = 7
    for swap in [True, False]:
        for start_corner in range(4):
            # relative_coordinates: Dict[int, Vector2] = get_coordinates(graph, [1, 2, 3, search_id])
            relative_coordinates: Dict[int, Vector2] = get_coordinates(graph, list(range(1, len(graph)+1)), start_corner)
            if swap:
                relative_coordinates = {num: Vector2(c.y, c.x) for num, c in relative_coordinates.items()}
            reversed_coords = {coord: num for num, coord in relative_coordinates.items()}
            coords = [relative_coordinates[i] for i in [1, 2, 3, search_id]]
            print(f"reltative_coords = {reversed_coords}")

            # t0, t1, t2 = Vector2(47, 30), Vector2(29, 59), Vector2(56, 35)
            t0, t1, t2 = Vector2(11, 20), Vector2(10, 22), Vector2(12, 20)

            rotation = (coords[1] - coords[0]).angle_to(t1 - t0)
            translation = t0 - coords[0]

            coords = [coord.rotated(rotation) for coord in coords]

            correct_orrientation = (t2 - t1).dot(coords[2] - coords[1]) <= 0.0
            # if not correct_orrientation:
            #     continue

            coords = [coord + translation for coord in coords]

            print(correct_orrientation, coords[-1])


def main() -> None:
    input_file = "input.txt"
    if len(sys.argv) > 1 and sys.argv[1] == "-test":
        input_file = "test_input.txt"

    input_data = (Path(__file__).parent / input_file).read_text(encoding="utf-8")
    solution = solve(input_data)
    print(f"Solution: \n\033[37m{solution}\033[0m")


if __name__ == "__main__":
    main()
