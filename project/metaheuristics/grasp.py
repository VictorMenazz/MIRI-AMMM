import numpy as np
import random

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

def grasp(N, D, d, n, m, alpha=0.5, max_iterations=100):
    best_C = None
    best_avg_compat = -np.inf

    for _ in range(max_iterations):
        # Construct phase (Greedy)
        C = set()
        department_counts = {p: 0 for p in range(1, D + 1)}

        while len(C) < sum(n):
            gains = []
            for i in range(N):
                if i in C:
                    continue

                # Check department constraint
                dept = d[i]
                if department_counts[dept] >= n[dept - 1]:
                    continue

                # Calculate compatibility gain
                gain = sum(m[i][j] for j in C)
                gains.append((gain, i))

            # Build Restricted Candidate List (RCL)
            gains.sort(reverse=True)
            threshold = gains[0][0] - alpha * (gains[0][0] - gains[-1][0])
            RCL = [i for gain, i in gains if gain >= threshold]

            # Randomly select from RCL
            selected = random.choice(RCL)
            C.add(selected)
            department_counts[d[selected]] += 1

        # Local search phase
        current_best_compat = avg_compatibility(C, m)
        for i in list(C):
            for j in range(N):
                if j not in C and d[i] == d[j]:  # j from the same department
                    # Try swapping i with j
                    new_C = (C - {i}) | {j}
                    new_compatibility = avg_compatibility(new_C, m)
                    if new_compatibility > current_best_compat:
                        C.remove(i)
                        C.add(j)
                        current_best_compat = new_compatibility

        # Track the best solution
        if current_best_compat > best_avg_compat:
            best_avg_compat = current_best_compat
            best_C = C

    return list(best_C), best_avg_compat