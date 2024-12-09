import numpy as np
from greedy import greedy_constructive
from local_search import local_search
from grasp import grasp


def main():
    # Example input data
    N = 8  # Total number of faculty members
    D = 2  # Number of departments
    d = [1, 1, 1, 1, 2, 2, 2, 2]  # Department assignments
    n = [3, 3]  # Required number of members per department
    m = np.array([
        [1.00, 0.50, 0.75, 0.90, 0.15, 0.40, 1.00, 0.90],
        [0.50, 1.00, 0.00, 0.00, 0.60, 0.80, 1.00, 0.00],
        [0.75, 0.00, 1.00, 0.25, 0.55, 0.75, 1.00, 0.60],
        [0.90, 0.00, 0.25, 1.00, 0.40, 0.20, 1.00, 0.10],
        [0.15, 0.60, 0.55, 0.40, 1.00, 0.15, 1.00, 0.15],
        [0.40, 0.80, 0.75, 0.20, 0.15, 1.00, 1.00, 0.20],
        [1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00],
        [0.90, 0.00, 0.60, 0.10, 0.15, 0.20, 1.00, 1.00]
    ])
    time_limit = 5

    print("Running Greedy Constructive Algorithm...")
    greedy_solution = greedy_constructive(N, D, d, n, m)
    greedy_solution_print = []
    for i in range(len(greedy_solution)):
        greedy_solution_print.append(greedy_solution[i] + 1)
    print(f"Greedy Solution: {greedy_solution_print}")

    print("\nRefining with Local Search...")
    refined_solution = local_search(greedy_solution, N, D, d, m, time_limit)
    refined_solution_print = []
    for i in range(len(refined_solution)):
        refined_solution_print.append(refined_solution[i] + 1)
    print(f"Refined Solution: {refined_solution_print}")

    print("\nRunning GRASP...")
    grasp_solution, grasp_avg_compat = grasp(N, D, d, n, m, alpha=0.5, max_iterations=100)
    grasp_solution_print = []
    for i in range(len(grasp_solution)):
        grasp_solution_print.append(grasp_solution[i] + 1)
    print(f"GRASP Solution: {grasp_solution_print}")
    print(f"GRASP Average Compatibility: {grasp_avg_compat:.4f}")


if __name__ == "__main__":
    main()
