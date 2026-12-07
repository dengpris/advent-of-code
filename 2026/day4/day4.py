
def find_min_substr_len(s: str) -> int:
    for i in range(1, len(s)):
        substr_to_test = list(s[0:i])
        flag = 1
        for pos, ch in enumerate(s):
            if ch == '?':
                continue
            substr_pos = pos % i
            if substr_to_test[substr_pos] == '?' or substr_to_test[substr_pos] == ch:
                substr_to_test[substr_pos] = ch
            else:
                flag = 0
                break
        if flag:
            print(f'Substring {substr_to_test} works for string {s}')
            return len(substr_to_test)
    return len(s)

def day4(file_path, part2=False):
    out = 0
    with open(file_path) as f:
        if part2:
            s = "".join(f.read().splitlines())
            return find_min_substr_len(s)
        for line in f.read().splitlines():
            out += find_min_substr_len(line)
    return out


# print(day4("input_sample2", part2=True))
print(day4("input", part2=True))