def solve(s):
    lines = s.splitlines()
    counts = {}
    for line in lines:
        if not line.strip():
            continue
        id_val = int(line.strip())
        counts[id_val] = counts.get(id_val, 0) + 1
    
    # Sort by count ascending, then by ID ascending to handle ties deterministically
    sorted_items = sorted(counts.items(), key=lambda x: (x[1], x[0]))
    
    least_common_ids = [item[0] for item in sorted_items[:3]]
    
    product = 1
    for id_val in least_common_ids:
        product *= id_val
        
    return str(product)