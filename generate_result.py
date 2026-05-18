import itertools
import random
from bisect import bisect_left


def alg(a):
    c = [0] + sorted(a)
    n = len(a)
    ans = 1
    for i in range(1, n + 1):
        for p in range(i + 1, n + 1):
            target = 2 * c[i] - c[p]
            q = bisect_left(c, target, 1, i + 1)
            if q > i or c[q] != target:
                q = 0
            if q != 0 and c[p] + c[q] == 2 * c[i]:
                ld = i - q
                rd = p - i
                k = 1 + 2 * min(ld + 1, rd)
                if ld == rd - 1:
                    k -= 1
                ans = max(ans, k)
    return ans


def brute(a):
    n = len(a)
    best = 1
    for mask in range(1, 1 << n):
        d = [a[i] for i in range(n) if (mask >> i) & 1]
        d.sort()
        k = len(d)
        m = (k + 1) // 2
        if d[0] + d[-1] == 2 * d[m - 1]:
            best = max(best, k)
    return best


def run():
    counterexamples = []

    for n in range(1, 8):
        for t in itertools.product(range(1, 7), repeat=n):
            arr = list(t)
            if alg(arr) != brute(arr):
                counterexamples.append(arr)

    random.seed(0)

    for n in (8, 9):
        while len(counterexamples) < 10:
            arr = [random.randint(1, 6) for _ in range(n)]
            if alg(arr) != brute(arr):
                counterexamples.append(arr)

    gt = 0
    lt = 0
    mismatches = 0
    while mismatches < 2000:
        n = random.randint(1, 9)
        arr = [random.randint(1, 6) for _ in range(n)]
        a = alg(arr)
        b = brute(arr)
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
    return "\n".join(lines)


if __name__ == "__main__":
    print(run())
