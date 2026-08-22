import matplotlib.pyplot as plt
import numpy as np

rows = 11
cols = 11

points = []

fig, ax = plt.subplots()

for row in range(rows):
    for col in range(cols):
        x = col
        y = row * (np.sqrt(3))/2

        if row % 2 == 0:
            x += 0.5
        if row % 2 == 1:
            if col == cols - 1:
                points.append((x + 1, y))
            
        points.append((x, y))
        if row % 2 == 1 and col % 3 == 1 or row % 2 == 0 and col % 3 == 2:
           points.remove((x, y))

points = np.array(points)

# Verbindingen tekenen
for i, p1 in enumerate(points):
    for j, p2 in enumerate(points):

        if i >= j:
            continue

        distance = np.linalg.norm(p1 - p2)

        if np.isclose(distance, 1):
            plt.plot(
                [p1[0], p2[0]],
                [p1[1], p2[1]],
                color = "black"
            )

plt.scatter(points[:, 0], points[:, 1])
plt.gca().set_aspect("equal")
plt.show()