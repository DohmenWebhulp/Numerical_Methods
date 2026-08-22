import numpy as np

def street():
    answers = []
    for y in range(3, 100):
        for x in range(1, y - 1):
            if np.sum(np.arange(1, x)) - np.sum(np.arange(x + 1, y + 1)) == 0:
                answers.append([x, y])
    return answers

def continued_fraction(a, b, n = 1):
    x = a[n]
    if x == 0:
        return 0
    for i in range(n - 1, -1, -1):
        x = a[i] + b[i + 1]/x
    return x
for n in range(1, 50):
    a = [np.random.randint(1, 10) for _ in range(n + 1)]
    b = [np.random.randint(1, 10) for _ in range(n + 1)]

    c = np.ones(n + 1)
    d = np.ones(n + 1)
    print(f"continued_fraction: {continued_fraction(a, b, n)}")