import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    if n <= 1:
        sys.stdout.write("0")
        return
    vals = data[2:]
    edges = []
    for i in range(0, min(3 * m, len(vals) - len(vals) % 3), 3):
        u, v, w = vals[i], vals[i + 1], vals[i + 2]
        edges.append((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    sys.stdout.write(str(total if taken == need else -1))

if __name__ == "__main__":
    main()
