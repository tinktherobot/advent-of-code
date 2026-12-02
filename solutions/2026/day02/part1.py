def solve(s):
    colors = "roygbv"
    color_to_idx = {c: i for i, c in enumerate(colors)}
    
    # Extract only the program characters (r, o, y, g, b, v) from the input
    program = []
    for ch in s:
        if ch in color_to_idx:
            program.append(ch)
    
    pos = 0  # Start at red waypoint (index 0)
    total = 0
    
    for c in program:
        idx = color_to_idx[c]
        dist = (idx - pos + 6) % 6
        if dist == 0:
            dist = 6
        total += dist
        pos = idx
    
    return total