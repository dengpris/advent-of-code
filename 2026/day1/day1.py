from collections import defaultdict
import time

def solve(lines, part2=False):
    d = defaultdict(int)
    for line in lines:
        num = int(line)
        d[num] += 1

    num1, num2, num3 = -1, -1, -1
    cnt1, cnt2, cnt3 = -9999, -9999, -9999

    for num, count in d.items():
        count *= -1 if part2 else 1
        if count > cnt1:
            num3, cnt3 = num2, cnt2
            num2, cnt2 = num1, cnt1
            num1, cnt1 = num, count
        elif count > cnt2:
            num3, cnt3 = num2, cnt2
            num2, cnt2 = num, count
        elif count > cnt3:
            num3, cnt3 = num, count

    return num1 * num2 * num3


def day1(filepath, part2=False):
    with open(filepath) as f:
        lines = f.readlines()
    return solve(lines, part2=part2)

print(day1('input', part2=True))