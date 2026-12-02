from collections import Counter
s = open('d2.txt').read().strip()
col = "roygbv"
cnt = Counter(s)
cur = 0  # red
total = 0
prog = []
while sum(cnt.values()):
    best = None
    for c in col:
        if cnt[c] == 0: continue
        d = ((col.index(c) - cur - 1) % 6) + 1
        if best is None or d > best[1]:
            best = (c, d)
    c, d = best
    cnt[c] -= 1
    total += d
    cur = (cur + d) % 6
    prog.append(c)
# sanity on examples
def sim(p):
    cur=0; t=0
    for c in p:
        d=((col.index(c)-cur-1)%6)+1
        t+=d; cur=(cur+d)%6
    return t
print("examples:", sim("rrbbyy"), sim("rvvvbg"), sim("groovyyoyo"), sim("roygbvroygbvroygbv"))
print("answer:", total, "len", len(s))
open('answer.txt','w').write(str(total))
