import os
import time
import numpy as np
from greedy import greedy_constructive
from local_search import local_search
from grasp import grasp


def load_instance(file_path):
    with open(file_path, "r") as f:
        lines = f.readlines()

    instance_data = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("D"):
            instance_data["D"] = int(line.split("=")[1].strip(" ;"))
        elif line.startswith("N"):
            instance_data["N"] = int(line.split("=")[1].strip(" ;"))
        elif line.startswith("n"):
            instance_data["n"] = list(map(int, line.split("=")[1].strip(" ;[]").split()))
        elif line.startswith("d"):
            instance_data["d"] = list(map(int, line.split("=")[1].strip(" ;[]").split()))
        elif line.startswith("m"):
            matrix = []
            i += 1
            while i < len(lines) and not lines[i].strip().endswith("];"):
                row = lines[i].strip("[] \n").split()
                matrix.append(list(map(float, row)))
                i += 1
            instance_data["m"] = np.array(matrix)
        i += 1

    return instance_data


def main():
    folder = "instance_generator/generated_instances"
    if not os.path.exists(folder):
        print(f"Folder '{folder}' does not exist. Please generate instances first.")
        return

    instance_files = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".dat")]
    if not instance_files:
        print(f"No instance files found in the folder '{folder}'.")
        return

    # Process each instance file
    for instance_file in instance_files:
        print("\n-----------------------------------------------------")
        print(f"Processing instance file: {instance_file}")

        data = load_instance(instance_file)
        N = data["N"]
        D = data["D"]
        d = data["d"]
        n = data["n"]
        m = data["m"]
        time_limit = 1
        alpha = 0.1
        max_iterations = 10

        print("Running Greedy Constructive Algorithm...")
        start_time = time.time()
        greedy_solution, greedy_avg_compat = greedy_constructive(N, D, d, n, m)
        end_time = time.time()
        greedy_time = end_time - start_time
        greedy_solution_print = []
        if greedy_solution is not None:
            for i in range(len(greedy_solution)):
                greedy_solution_print.append(greedy_solution[i] + 1)
            print(f"Greedy Solution: {greedy_solution_print}")
            print(f"Greedy Average Compatibility: {greedy_avg_compat:.4f}")

            print("\nRefining with Local Search...")
            start_time = time.time()
            greedy_ls_solution, greedy_ls_avg_compat = local_search(greedy_solution, N, D, d, m, time_limit)
            end_time = time.time()
            greedy_ls_time = end_time - start_time
            greedy_ls_solution_print = []
            for i in range(len(greedy_ls_solution)):
                greedy_ls_solution_print.append(greedy_ls_solution[i] + 1)
            print(f"Greedy + LS Solution: {greedy_ls_solution_print}")
            print(f"Greedy + LS Average Compatibility: {greedy_ls_avg_compat:.4f}")
            print(f"Greedy + LS Execution Time: {greedy_ls_time:.3f} seconds")
        else:
            print("Not feasible solution")
        print(f"Greedy Execution Time: {greedy_time:.3f} seconds")

        print("\nRunning GRASP...")
        start_time = time.time()
        grasp_solution, grasp_avg_compat = grasp(N, D, d, n, m, alpha, max_iterations)
        end_time = time.time()
        grasp_time = end_time - start_time
        grasp_solution_print = []
        for i in range(len(grasp_solution)):
            grasp_solution_print.append(grasp_solution[i] + 1)
        print(f"GRASP Solution: {grasp_solution_print}")
        print(f"GRASP Average Compatibility: {grasp_avg_compat:.4f}")
        print(f"GRASP Execution Time: {grasp_time:.3f} seconds")
        print("-----------------------------------------------------")


if __name__ == "__main__":
    main()
