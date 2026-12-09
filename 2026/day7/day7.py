from collections import deque, defaultdict
from z3 import Real, Solver, sat
from typing import NamedTuple

# Part 1 
class Grid:
    def __init__(self):
        self.grid = {}

    def _find_shovel(self, lines):
        q = deque(lines)
        while q:
            line = q.popleft()
            if result := self._calculate_pos(line): # walrus!
                node, pos = result
                self.grid[node] = pos
                print(f"found {node} at {pos}!")
                if node == "SHOVEL":
                    return pos 
            else:
                q.append(line)
    
    def _calculate_pos(self, instruction) -> tuple[str, tuple[int, int]] | None:
        if "is at" in instruction:
            node, pos = instruction.split(" is at ")
            pos = tuple(int(num) for num in pos.split(','))
            
        elif "is between" in instruction:
            node, targets = instruction.split(" is between ")
            t1, t2 = targets.split(" and ")
            if self.grid.get(t1) is None or self.grid.get(t2) is None:
                # print(f'cannot calculate {node} because {t1} or {t2} dne')
                return None
            pos = tuple((a + b) // 2 for a, b in zip(self.grid.get(t1), self.grid.get(t2)))

        elif "from" in instruction:
            node, rest = instruction.split(" is ")
            delta, target = rest.split(" from ")
            if self.grid.get(target) is None:
                return None
            delta = (int(num) for num in delta.split(','))
            pos = tuple(a + b for a, b in zip(delta, self.grid.get(target)))
        
        return node, pos

# Redid everything for Part 2...
class Node:
    def __init__(self, name):
        self.name = name
        self.x = Real(f"{name}_x")
        self.y = Real(f"{name}_y")

def solve(lines):
    def parse_input(lines):
        parsed = []
        keys = set()
        for instruction in lines:
            # {node} {action (at, between, from) {pos} {target} {target2} {delta}}
            if "is at" in instruction:
                node, pos = instruction.split(" is at ")
                pos = tuple(int(num) for num in pos.split(','))
                parsed.append((node, "at", pos, None, None, None))
                
            elif "is between" in instruction:
                node, targets = instruction.split(" is between ")
                t1, t2 = targets.split(" and ")
                parsed.append((node, "between", None, t1, t2, None))
                keys.add(t1)
                keys.add(t2)
    
            elif "from" in instruction:
                node, rest = instruction.split(" is ")
                delta, target = rest.split(" from ")
                delta = (int(num) for num in delta.split(','))
                parsed.append((node, "from", None, target, None, delta))
                keys.add(target)
            
            keys.add(node)
        return parsed, keys
    
    s = Solver()
    parsed, keys = parse_input(lines)
    nodes = {key: Node(key) for key in keys}

    for instruction in parsed:
        node, action, pos, target, target2, delta = instruction
        match action:
            case 'at':
                x, y = pos
                s.add(nodes[node].x == x)
                s.add(nodes[node].y == y)
            case 'between':
                s.add(2 * nodes[node].x == nodes[target].x + nodes[target2].x)
                s.add(2 * nodes[node].y == nodes[target].y + nodes[target2].y)
            case 'from':
                dx, dy = delta
                s.add(nodes[node].x == nodes[target].x + dx)
                s.add(nodes[node].y == nodes[target].y + dy)

    if s.check() != sat:
        return -1
    # Is this cheating?
    m = s.model()
    return m[nodes['X'].x].as_long(), m[nodes['X'].y].as_long()
    

def day7(file_path, part2=False):
    with open(file_path) as f:
        lines = [line.strip() for line in f.readlines()]
        g = Grid()
        if part2:
            return solve(lines)
        return g._find_shovel(lines)

print(day7('input_sample'))
print(day7('input', part2=True))