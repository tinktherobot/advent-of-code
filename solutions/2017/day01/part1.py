def solve(s):
    if not s:
        return 0
    n = len(s)
    total = 0
    for i in range(n):
        if s[i] == s[(i + 1) % n]:
            total += int(s[i])
    return total

if __name__ == '__main__':
    assert solve("1122") == 3
    assert solve("1111") == 4
    assert solve("1234") == 0
    assert solve("91212129") == 9