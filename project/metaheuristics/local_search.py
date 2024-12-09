import numpy as np
import time

def avg_compatibility(C, m):
    # Calculate the average compatibility for a given committee C
    total_compat = 0
    count = 0
    for i in C:
        for j in C:
            if i != j:
                total_compat += m[i][j]
                count += 1
    return total_compat / count if count > 0 else 0


def local_search(C, N, D, d, m, time_limit):
    C_prime = set(C)  # Initialize C' as a copy of C
    best_compatibility = avg_compatibility(C_prime, m)  # Calculate initial average compatibility

    # Start the local search loop
    start_time = time.time()
    while time.time() - start_time <= time_limit:
        # Sort C' by compatibility (ascending)
        sC = sorted(C_prime, key=lambda i: sum(m[i][j] for j in C_prime if i != j))

        swap = None  # Initialize swap as empty

        # Try swapping each member i with every candidate j
        for i in sC:
            for j in range(N):
                if j not in C_prime and d[i] == d[j]:  # j is not in C' and is from the same department as i
                    # Check if the swap improves compatibility
                    new_C = (C_prime - {i}) | {j}  # Swap i with j
                    new_compatibility = avg_compatibility(new_C, m)

                    if new_compatibility > best_compatibility:
                        best_compatibility = new_compatibility
                        swap = (i, j)  # Store the best swap

        if swap is None:
            # No improvement found, return the current solution
            return list(C_prime)

        # Perform the swap
        i, j = swap
        C_prime.remove(i)
        C_prime.add(j)

    return list(C_prime)  #