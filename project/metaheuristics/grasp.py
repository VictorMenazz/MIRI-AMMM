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

                dept = d[i]
                if department_counts[dept] >= n[dept - 1]:
                    continue

                gain = sum(m[i][j] for j in C)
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
        current_best_compat = avg_compatibility(C, m)
        swap = None
        for i in list(C):
            for j in range(N):
                if j not in C and d[i] == d[j]:  # j from the same department
                    new_C = (C - {i}) | {j}
                    new_compatibility = avg_compatibility(new_C, m)
                    if new_compatibility > current_best_compat:
                        swap = (i, j)
                        current_best_compat = new_compatibility

        if current_best_compat > best_avg_compat:
            best_avg_compat = current_best_compat
            if swap:
                i, j = swap
                if i in C:
                    C.remove(i)
                C.add(j)
            best_C = C

    return list(best_C), best_avg_compat