class Waypoint:
    def __init__(self, pattern):
        self.pattern = pattern
        self.size = len(pattern)
        self.pattern_pos = {ch: idx for idx, ch in enumerate(pattern)}
        self.distances = self._build_distance_dict()

    def _build_distance_dict(self) -> dict:
        d = dict()
        for i in range(self.size):
            for j in range(i, self.size):
                c1, c2 = self.pattern[i], self.pattern[j]
                d[c1+c2] = j-i
                d[c2+c1] = self.size - (j-i)
        return d

    def solve(self, line):
        out = 0
        for i in range(len(line)-1):
            c1, c2 = line[i], line[i+1]
            # print(f'Travelling {d[c1+c2]} spaces from {c1} to {c2}')
            out += self.distances[c1+c2]
        return out

    def solve_p2(self, line):
        d = dict()
        out = 0
        for ch in line:
            d[ch] = d[ch] + 1 if d.get(ch) != None else 1

        for v in d.values():
            out += (v-1) * 6 # get same letters, i.e bbb
            # print(f'Adding {(v-1) * 6} distance for repeated char')
        # greedy diff letters, start at r since r always exists
        curr_chr = 'r'
        while len(d) > 1:
            curr_pos = self.pattern_pos.get(curr_chr)
            for i in range(1, len(self.pattern)):
                next_pos = curr_pos - i # find max by going backwards 
                next_chr = self.pattern[next_pos]
                if d.get(next_chr) is not None:
                    d.pop(next_chr)
                    # print(f'Adding {self.size - (curr_pos - next_pos)} distance for {curr_chr} to {next_chr}')
                    out += self.size - (curr_pos - next_pos)
                    curr_chr = next_chr
                    break
        return out

def day2(filepath, part2=False):
    with open(filepath) as f:
        line = "r" + f.read().strip() # initial position is r
    waypoint = Waypoint("roygbv")
    return waypoint.solve(line) if not part2 else waypoint.solve_p2(line)

print(day2("input_sample", part2=True))
print(day2("input", part2=True))