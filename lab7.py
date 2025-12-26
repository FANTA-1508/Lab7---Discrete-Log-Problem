import sys
import math

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    iterator = iter(input_data)
    try:
        g = int(next(iterator))  
        a = int(next(iterator))  
        p = int(next(iterator))  
    except StopIteration:
        return

    m = int(math.ceil(math.sqrt(p)))

    table = {}
    curr = 1
    for j in range(m):
        if curr not in table:
            table[curr] = j
        curr = (curr * g) % p

    try:
        factor = pow(pow(g, m, p), -1, p)
    except ValueError:
        return

    cur_val = a

    for i in range(m + 2):
        if cur_val in table:
            j = table[cur_val]
            x = i * m + j
    
            if pow(g, x, p) == a:
                print(x)
                return

        cur_val = (cur_val * factor) % p

if __name__ == "__main__":
    solve()
