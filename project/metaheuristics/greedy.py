import numpy as np

#N: Total number of faculty members.
#D: Number of departments.
#d: Array of department indices for each member.
#n: Array of required members per department.
#m: Compatibility matrix (𝑁×𝑁).

def greedy_constructive(N, D, d, n, m):
    # Initialize committee
    C = set()
    department_counts = {p: 0 for p in range(1, D + 1)}

    # Function to check low compatibility constraint
    def satisfies_low_compatibility(i, j, C, m):
        for k in C:
            if k != j and m[i][k] > 0.85 and m[k][j] > 0.85:
                return True
        return False

    while len(C) < sum(n):
        best_member = None
        best_gain = -np.inf

        for i in range(N):
            if i in C:
                continue

            # Check department constraint
            dept = d[i]
            if department_counts[dept] >= n[dept - 1]:
                continue

            # Check compatibility
            gain = sum(m[i][j] for j in C)

            # Ensure no violations of low compatibility mediation
            if any(m[i][j] == 0 for j in C):  # Incompatible member
                continue

            # Ensure no violations of low compatibility mediation
            for j in C:
                if 0 < m[i][j] < 0.15:
                    if not satisfies_low_compatibility(i, j, C, m):
                        continue  # Skip this candidate as it violates the constraint

            # If no constraints are violated, consider this member
            if gain > best_gain:
                best_member = i
                best_gain = gain

        # Add best member to committee
        if best_member is not None:
            C.add(best_member)
            department_counts[d[best_member]] += 1

    return list(C)
