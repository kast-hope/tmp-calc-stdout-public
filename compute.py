import itertools, random

random.seed(0)

def alg(A):
    c = [0] + sorted(A)
    n = len(A)
    ans = 1
    for i in range(1, n + 1):
        for p in range(i + 1, n + 1):
            target = 2 * c[i] - c[p]
            q = 0
            for j in range(1, i + 1):
                if c[j] == target:
                    q = j
                    break
            if q != 0 and c[p] + c[q] == 2 * c[i]:
                ld = i - q
                rd = p - i
                k = 1 + 2 * min(ld + 1, rd)
                if ld == rd - 1:
                    k -= 1
                ans = max(ans, k)
    return ans

def brute(A):
    n = len(A)
    best = 0
    for mask in range(1, 1 << n):
        D = [A[i] for i in range(n) if (mask >> i) & 1]
        D.sort()
        k = len(D)
        m = (k + 1) // 2
        if D[0] + D[-1] == 2 * D[m - 1]:
            best = max(best, k)
    return best

counterexamples = []
for n in range(1, 8):
    for t in itertools.product(range(1, 7), repeat=n):
        A = list(t)
        if alg(A) != brute(A):
            counterexamples.append(A)

for n in (8, 9):
    while len(counterexamples) < 10:
        A = [random.randint(1, 6) for _ in range(n)]
        if alg(A) != brute(A):
            counterexamples.append(A)

gt = 0
lt = 0
mismatches = 0
while mismatches < 2000:
    n = random.randint(1, 9)
    A = [random.randint(1, 6) for _ in range(n)]
    a = alg(A)
    b = brute(A)
    if a != b:
        mismatches += 1
        if a > b:
            gt += 1
        else:
            lt += 1

lines = []
for i, arr in enumerate(counterexamples[:10], 1):
    lines.append(f"{i}: {arr}")
lines.append(f"alg>brute: {gt}")
lines.append(f"alg<brute: {lt}")

with open("result.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines))
    f.write("\n")

print("\n".join(lines))
