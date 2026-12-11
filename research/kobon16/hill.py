import sys, json, random, math, time
sys.path.insert(0, r"research/kobon16")
from kobon import parse_lean
from augment import base_triangles

def load_forced():
    lines, _ = parse_lean(r"research/kobon16/N016T00072H391cf79a.lean")
    from augment import inter
    i, j, k = 3, 6, 15
    V = inter(lines[i], lines[j])
    a, b, c = lines[k]
    lines = list(lines)
    lines[k] = (a, b, -(a * V[0] + b * V[1]))
    return lines

def main(steps=100000, seed=0):
    random.seed(seed)
    lines = load_forced()
    cur = len(base_triangles(lines))
    best = cur
    print("start", cur, flush=True)
    scale = 60.0
    sigma = 2.0
    last_improve = 0
    t0 = time.time()
    for step in range(steps):
        l = random.randrange(len(lines))
        a, b, c = lines[l]
        norm = math.hypot(a, b)
        na = a + random.gauss(0, sigma) * norm * 1e-3
        nb = b + random.gauss(0, sigma) * norm * 1e-3
        nc = c + random.gauss(0, sigma) * scale
        new = (na, nb, nc)
        lines[l] = new
        cnt = len(base_triangles(lines))
        if cnt >= cur:
            cur = cnt
            if cnt > best:
                best = cnt
                last_improve = step
                json.dump(lines, open(r"research/kobon16/hill_best.json", "w"))
                print(f"step {step}: best {best}  elapsed {time.time()-t0:.0f}s", flush=True)
                if best >= 73:
                    print("FOUND 73")
                    return
        else:
            lines[l] = (a, b, c)
        if step - last_improve > 2000:
            # basin hop: kick a random line hard and keep it
            l = random.randrange(len(lines))
            a, b, c = lines[l]
            lines[l] = (a + random.gauss(0, 1) * 50, b + random.gauss(0, 1) * 50,
                        c + random.gauss(0, 1) * 300)
            cur = len(base_triangles(lines))
            last_improve = step
        if step % 10000 == 0:
            print(f"... {step} cur {cur} best {best} elapsed {time.time()-t0:.0f}s", flush=True)
    print("done best", best)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 100000, int(sys.argv[2]) if len(sys.argv) > 2 else 0)
