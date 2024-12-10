import numpy as np
import random

def avg_compatibility(C, m):
    # Average compatibility for a given committee C
    total_compat = 0
    count = 0
    for i in C:
        for j in C:
            if i < j:
                total_compat += m[i][j]
                count += 1
    return total_compat / count if count > 0 else 0

def satisfies_low_compatibility(i, j, C, m):
    for k in C:
        if k != j and m[i][k] > 0.85 and m[k][j] > 0.85:
            return True
    return False

def grasp(N, D, d, n, m, alpha, max_iterations):
    best_C = set()
    best_avg_compat = -np.inf

    for _ in range(max_iterations):
        # Construct phase
        C = set()
        department_counts = {p: 0 for p in range(1, D + 1)}

        # select the first member based on compatibility with all others
        compatibility_sums = m.sum(axis=1)
        first_member = int(compatibility_sums.argmax())

        C.add(first_member)
        department_counts[d[first_member]] += 1

        while len(C) != sum(n):
            AvgC = []
            for i in range(N):
                if i in C:
                    continue

                # Check department constraint
                dept = d[i]
                if department_counts[dept] >= n[dept - 1]:
                    continue

                # low compatibility mediation
                if any(m[i][j] == 0 for j in C):  # Incompatible member
                    continue
                # Check compatibility
                gain = sum(m[i][j] for j in C)

                # low compatibility mediation
                for j in C:
                    if i < j and 0 < m[i][j] < 0.15:
                        if not satisfies_low_compatibility(i, j, C, m):
                            continue

                AvgC.append((gain, i))

            if AvgC is None:
                return None, 0

            # RCL
            AvgC.sort(reverse=True)
            threshold = AvgC[0][0] - alpha * (AvgC[0][0] - AvgC[-1][0])
            RCL = [i for gain, i in AvgC if gain >= threshold]

            # Randomly select from RCL
            selected = random.choice(RCL)
            C.add(selected)
            department_counts[d[selected]] += 1

        # Local search phase
        C_prime = set(C)
        current_best_compat = avg_compatibility(C_prime, m)

        # Sort (ascending)
        while 1:
            sC = sorted(C_prime, key=lambda i: sum(m[i][j] for j in C_prime if i != j))

            swap = None
            for i in sC:
                for j in range(N):
                    if j not in C_prime and d[i] == d[j]:  # j from the same department
                        new_C = (C_prime - {i}) | {j}
                        new_compatibility = avg_compatibility(new_C, m)
                        if new_compatibility > current_best_compat:
                            swap = (i, j)
                            current_best_compat = new_compatibility
            if swap is None:
                break
            i, j = swap
            C_prime.remove(i)
            C_prime.add(j)

        if current_best_compat > best_avg_compat:
            best_avg_compat = current_best_compat
            best_C = C_prime

    return list(best_C), best_avg_compat