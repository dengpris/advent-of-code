import math
import heapq
from collections import deque, defaultdict

class Grid:
    def __init__(self, connections):
        self.grid = self._build_grid_from_connections(connections)
        self.size = int(math.sqrt(len(self.grid)))
        self.vertices = self._find_vertices()
        self.coordinates = self._build_virtual_grid()

    def _build_grid_from_connections(self, connections):
        grid = defaultdict(set)
        for conn in connections:
            source, d_temp = conn.split('-')
            source = int(source)
            dest = [int(x) for x in d_temp.split(',')]

            grid[source].update(dest)
            for d in dest:
                grid[d].add(source)

        return grid

    def _find_vertices(self):
        vertices = []
        for node in self.grid.keys():
            if len(self.grid[node]) == 2: # vertices have two edges
                vertices.append(node)
        return vertices

    def _build_virtual_grid(self):
        coordinates = [[-1 for col in range(self.size)] for row in range(self.size)]
        start = self.vertices[0]
        # build borders
        def _build_border(start, nxt):
            border = [start]
            q = deque([(start, nxt)])
            while q:
                prev, curr = q.pop()
                border.append(curr)
                if len(self.grid[curr]) == 2 and prev is not None:
                    break # Reached end of edge
                for neighbour in self.grid[curr]:
                    # Ensure it is a corner/edge and it is not already visited
                    if len(self.grid[neighbour]) > 3 or neighbour == prev:
                        continue
                    q.append((curr, neighbour))
            return border
        # build horizontal and vertical border
        right, down = self.grid[start]
        h_border = _build_border(start, right)
        v_border = _build_border(start, down)
        for pos, node in enumerate(h_border):
            coordinates[0][pos] = node
        for pos, node in enumerate(v_border):
            coordinates[pos][0] = node

        # populate down-right: (x-1,y) and (y-1,x) should have two common neighbours (incl. top-left)
        for y in range(1, self.size):
            for x in range(1, self.size):
                left, up = coordinates[x][y-1], coordinates[x-1][y]
                common_a, common_b = self.grid[left] & self.grid[up] 
                coordinates[x][y] = common_a if common_a != coordinates[x-1][y-1] else common_b
        return coordinates

    def get_centre(self):
    # # Note: better optimzation: Run BFS twice from two corners, iterate dist until match
    #     for node in self.grid.keys():
    #         dist = None
    #         for vertex in self.vertices:
    #             curr_dist = self.get_distance(start=node, end=vertex)
    #             if dist is None:
    #                 dist = curr_dist
    #             elif dist != curr_dist:
    #                 break
    #         else:
    #             return node
    #     return -1
        centre = self.size // 2
        return self.coordinates[centre][centre]

    def get_coordinates(self, node):
        for y in range(len(self.coordinates)):
            for x in range(len(self.coordinates)):
                if self.coordinates[y][x] == node:
                    return (y, x)

    def reorient(self):
        pass

    def get_distance(self, start, end):
        dist = defaultdict(lambda: float("inf"))
        dist[start] = 0

        pq = []
        heapq.heappush(pq, (0, start))
        while pq:
            d, curr = heapq.heappop(pq)
            if curr == end:
                return d # Greedy since all edges = 1
            if d > dist[curr]:
                continue
            for neighbour in self.grid.get(curr):
                if dist[neighbour] > (d + 1):
                    dist[neighbour] = d + 1
                    heapq.heappush(pq, (dist[neighbour], neighbour))
        return -1 # Unreachable

def day6(file_path, part2=False):
    with open(file_path) as f:
        connections = [line.strip() for line in f.readlines()]
        g = Grid(connections)
        if not part2:
            return g.get_centre()

        print(g.get_coordinates(1))
        print(g.get_coordinates(2))
        print(g.get_coordinates(3))
        # Looks like I got lucky, just had to add 20 and 26 to my answer
        return g.get_coordinates(2026)

# print(day6('input_sample'))
# print(day6('input_sample', part2=True))
print(day6('input', part2=True))
