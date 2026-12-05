def solve(s):
    lines = s.split('\n')
    while lines and lines[-1] == '':
        lines.pop()
    
    if not lines:
        return "0"
    
    R = len(lines)
    C = max(len(l) for l in lines) if lines else 0
    
    grid = []
    for l in lines:
        row = list(l.ljust(C, '.'))
        grid.append(row)
    
    total = 0
    
    # For each pair of rows (r1, r2), the square size d = r2 - r1.
    # We need columns c1 such that all four corners are trees:
    #   grid[r1][c1], grid[r1][c1+d], grid[r2][c1], grid[r2][c1+d]
    
    for r1 in range(R):
        for r2 in range(r1 + 1, R):
            d = r2 - r1
            if d >= C:
                break
            
            # Find columns where both row r1 and row r2 have trees
            for c1 in range(C - d):
                if grid[r1][c1] == '#' and grid[r2][c1] == '#':
                    if grid[r1][c1 + d] == '#' and grid[r2][c1 + d] == '#':
                        total += 1
    
    return str(total)