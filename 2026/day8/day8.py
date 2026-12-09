import math

# def create_pwd(s: list[chr], n: int, max_len: int):
#     if len(s) >= max_len:
#         return s
#     for idx in range(2*n, n-1, -1):
#         s.append(s[idx])
#     return create_pwd(s, n+1, max_len)

def find_triangular_idx(n):
    return math.ceil(0.5 * (math.sqrt(8 * n + 1) - 1))

def get_pwd_chr(pos, seed):
    while pos > len(seed):
        tri_idx = find_triangular_idx(pos-len(seed)) # tri step (for idx 7 and 8, tri_idx = 2)
        tri_num = (tri_idx) * (tri_idx + 1) // 2 
        str_len = tri_num + len(seed) # full tri step len (3 + 5)
        diff = str_len - pos # go backwards since we are reversing (8-7=1, 8-8=0)
        pos = tri_idx + diff
    return seed[pos-1]

def day7(file_path, part2=False):
    with open(file_path) as f:
        lines = f.readlines()

    seed = lines[0].split()[-1]
    pwd_start = int(lines[1].split()[-1]) 
    pwd_len = int(lines[2].split()[-1])

    if part2:
        pwd_start += 100000000000000

    pwd = [get_pwd_chr(i, seed) for i in range(pwd_start, pwd_start + pwd_len)]
    # generated_pwd = create_pwd(list(seed), tri_idx)
    # return tri_idx
    # generated_pwd = create_pwd(list(seed), 0, pwd_start + pwd_len)
    return "".join(pwd)

print(find_triangular_idx(1))
print(find_triangular_idx(2))
print(find_triangular_idx(3))
print(day7('input_sample', part2=True))
print(day7('input', part2=True))