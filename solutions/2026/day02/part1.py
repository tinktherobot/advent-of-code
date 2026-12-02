def solve(s):
    colors = "roygbv"
    pos = 0  # start at red waypoint (index 0)
    total = 0
    for ch in s.strip():
        if ch not in colors:
            continue
        target = colors.index(ch)
        current_color_index = pos % 6
        dist = (target - current_color_index) % 6
        if dist == 0:
            dist = 6
        total += dist
        pos += dist
    return total