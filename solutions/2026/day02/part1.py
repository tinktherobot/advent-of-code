def solve(s):
    colors = "roygbv"
    pos = 0
    for c in s.strip():
        idx = colors.index(c)
        dist = (idx - pos) % 6
        if dist == 0:
            dist = 6
        pos += dist
    return pos