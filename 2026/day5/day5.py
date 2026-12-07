from collections import deque

class Microwave:
    def __init__(self, s, btn_press=3):
        self.value = 0
        self.operands = self._parse_operands(s)
        self.nums = {}
        self.permutations = self._get_permutations(max_len=btn_press)

    def _parse_operands(self, s):
        return s.strip('[]').split('] [')

    def _get_permutations(self, max_len=3):
        out = []
        def backtrack(path):
            if path:
                out.append(list(path))
            if len(path) == max_len:
                return 
            
            for op in self.operands:
                if not path and not (op.isdigit() or '->' in op):
                    continue # Ensure first element is digit
                path.append(op)
                backtrack(path)
                path.pop()

        backtrack([])
        return out
    
    def digit_replace(self, A, B):
        val = str(self.value)
        return int(val.replace(A, B))

    def operate(self, operand):
        match operand:
            case "bksp":
                if self.value > 10:
                    self.value = int(str(self.value)[:-1])
                else:
                    self.value = 0
            case "oct":
                self.value = int(oct(self.value).removeprefix('0o'))

        match operand[0]:
            case "*":
                self.value *= int(operand[1])
            case "/":
                self.value //= int(operand[1]) 

        if operand.isdigit():
            self.value = self.value * 10 + int(operand)

        if '->' in operand:
            (A, B) = operand.split("->")
            self.value = self.digit_replace(A, B)
        
        return self.value

    def get_operate_result(self, commands):
        self.value = 0
        for op in commands:
            self.operate(op)
        return self.value

def day5(file_path, part2=False):
    with open(file_path) as f:
        m = Microwave(f.read().strip())
        out = 0

        if part2:
            m.nums[0] = 1
            q = deque()
            # BFS, push [num] and [0->x] first
            for op in m.operands:
                if op.isdigit() or '->' in op:
                    q.append((0, op))

            while q:
                old_val, op = q.pop()
                m.value = old_val # Need to clean up this m.value thing, clunky for part 2
                new_val = m.operate(op)
                if new_val > 9999 or m.nums.get(new_val) != None:
                    continue
                # New value is valid, continue with other commands
                m.nums[new_val] = 1
                out += new_val
                for op in m.operands:
                    q.append((new_val, op))

        else:
            for perm in m.permutations:
                res = m.get_operate_result(perm)
                if m.nums.get(res) == None:
                    m.nums[res] = 1
                    out += res
                    
        return out

# print(day5('input_sample', part2=True))
print(day5('input', part2=True))
