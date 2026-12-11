import sys, re
sys.path.insert(0, r"research/kobon16/line-order/line-order-master")
import lineorder
import numpy as np

def parse_word_line(line):
    payload = line.split(')', 1)[1] if ')' in line else line
    toks = payload.split()
    word = []
    for t in toks:
        stars = t.count('*')
        pos = int(t.replace('*', ''))
        word.append((pos, 2 + stars))
    return word

def build_table(word, n):
    slots = list(range(n))
    rows = [[] for _ in range(n)]
    for pos, k in word:
        block = slots[pos:pos+k]
        for idx, ln in enumerate(block):
            others = [x + 1 for j, x in enumerate(block) if j != idx]
            entry = others[0] if k == 2 else others
            rows[ln].append(entry)
        slots[pos:pos+k] = block[::-1]
    return rows

line = open(r"research/kobon16/hits9.txt", encoding="utf-16").readline().strip()
print("WORD:", line)
word = parse_word_line(line)
n = 9
table = build_table(word, n)
print("TABLE:")
for r in table:
    print(" ", r)

res = lineorder.find_lines(table, show_plots=False, maxiter=20000)
print("STATUS:", res.get("status"))
if res.get("status") == "OK":
    print("LINES:", res.get("lines"))
    np.save(r"research/kobon16/hit9_lines.npy", np.array(res["lines"]))
