import numpy as np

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

def satisfies_low_compatibility(i, j, C, m):
    for k in C:
        if k != j and m[i][k] > 0.85 and m[k][j] > 0.85:
            return True
    return False

#N: Total number of faculty members.
#D: Number of departments.
#d: Array of department indices for each member.
#n: Array of required members per department.
#m: Compatibility matrix (𝑁×𝑁).
def greedy_constructive(N, D, d, n, m):
    C = set()
    department_counts = {p: 0 for p in range(1, D + 1)}

    # select the first member based on compatibility with all others
    compatibility_sums = m.sum(axis=1)
    first_member = int(compatibility_sums.argmax())

    C.add(first_member)
    department_counts[d[first_member]] += 1

    while len(C) != sum(n):
        best_member = None
        best_gain = -np.inf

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

            # If no constraints are violated, consider this member
            if gain > best_gain:
                best_member = i
                best_gain = gain


        if best_member is None:
            return None, 0

        C.add(best_member)
        department_counts[d[best_member]] += 1

    return list(C), avg_compatibility(C, m)
