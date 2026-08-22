import numpy as np

def pi_appr(num_terms):

    pi = 4 * np.sum([(-1)**i / (2*i + 1) for i in range(num_terms)])
    return pi

np.set_printoptions(precision = 10)

pi_approx_1 = 355/113
pi_approx_2 = 22/7

diff_1 = np.abs(pi_approx_1 - np.pi)
diff_2 = np.abs(pi_approx_2 - np.pi)

print(diff_1); print(diff_2)

for i in range(1, 10000):
    pi_approx_3 = pi_appr(i)
    diff_3 = np.abs(pi_approx_3 - np.pi)
print(diff_3)

