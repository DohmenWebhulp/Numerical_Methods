import numpy as np

i = 1

def partitions(n):
    p = [0] * (n + 1)
    p[0] = 1

    for k in range(1, n + 1):
        for i in range(k, n + 1):
            p[i] += p[i - k]

    return p[n]

for i in range(1, 100):
    print(f"Number of partitions for {i}: {partitions(i)}")


