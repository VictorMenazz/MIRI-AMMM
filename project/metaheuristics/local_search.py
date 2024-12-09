import numpy as np
import time

def avg_compatibility(C, m):
    # Calculate the average compatibility for a given committee C
    total_compat = 0
    count = 0
    for i in C:
        for j in C:
            if i < j:
                total_compat += m[i][j]
                count += 1
    return total_compat / count if count > 0 else 0


def local_search(C, N, D, d, m, time_limit):
    C_prime = set(C)
    best_compatibility = avg_compatibility(C_prime, m)

    start_time = time.time()
    while time.time() - start_time <= time_limit:
        # Sort (ascending)
        sC = sorted(C_prime, key=lambda i: sum(m[i][j] for j in C_prime if i != j))

        swap = None
        # Try swapping each member i with every candidate j
        for i in sC:
            for j in range(N):
                if j not in C_prime and d[i] == d[j]:
                    new_C = (C_prime - {i}) | {j}  # Swap i with j
                    new_compatibility = avg_compatibility(new_C, m)

                    if new_compatibility > best_compatibility:
                        best_compatibility = new_compatibility
                        swap = (i, j)

        if swap is None:
            return list(C_prime), best_compatibility

        i, j = swap
        C_prime.remove(i)
        C_prime.add(j)

    return list(C_prime), best_compatibility