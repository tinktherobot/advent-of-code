from collections import Counter

def solve(s):
    lines = s.strip().splitlines()
    ids = [int(line) for line in lines if line.strip()]
    counts = Counter(ids)
    top3 = [x[0] for x in counts.most_common(3)]
    return top3[0] * top3[1] * top3[2]