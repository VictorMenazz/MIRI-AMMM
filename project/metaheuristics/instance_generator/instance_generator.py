# instance_generator.py
import os
import numpy as np
import random

def generate_random_instance(N, D, n, output_folder):
    """
    Generates a random instance for the committee selection problem.

    Parameters:
    N (int): Number of faculty members
    D (int): Number of departments
    n (list): List containing the number of required members per department
    output_folder (str): The folder where the generated instance will be saved
    """
    # Step 1: Generate department assignments for each member
    d = []
    department_sizes = [0] * D
    members_per_department = {i: [] for i in range(D)}  # Track members in each department

    # Ensure that each department gets the required number of members
    for i in range(N):
        valid_dept = False
        while not valid_dept:
            dept = random.randint(0, D - 1)
            if department_sizes[dept] < n[dept]:  # Check if department has space
                d.append(dept)
                department_sizes[dept] += 1
                members_per_department[dept].append(i)  # Track which members belong to which department
                valid_dept = True

    # Step 2: Generate a random compatibility matrix
    m = np.random.rand(N, N)  # Random values between 0 and 1
    np.fill_diagonal(m, 1)  # The diagonal should be 1 (a member's compatibility with themselves)

    # Apply low compatibility constraint: m[i][j] < 0.15 for 0 < m[i][j] < 0.15
    for i in range(N):
        for j in range(i + 1, N):
            if m[i][j] < 0.15:
                m[i][j] = random.uniform(0.85, 1.0)  # Ensuring high compatibility when low compatibility is present
                m[j][i] = m[i][j]  # The matrix is symmetric

    # Step 3: Save the instance as a .dat file
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    instance_filename = f"{output_folder}/instance_{N}_{D}.dat"

    with open(instance_filename, "w") as f:
        f.write(f"D = {D};\n")
        f.write(f"n = {n};\n")
        f.write(f"N = {N};\n")
        f.write(f"d = {d};\n")
        f.write(f"m = [\n")
        for row in m:
            f.write("    " + " ".join(f"{x:.2f}" for x in row) + "\n")
        f.write("];\n")

    print(f"Instance generated and saved as {instance_filename}")

def generate_multiple_instances(min_size, max_size, step_size, D, n, output_folder):
    """
    Generates multiple instances with increasing sizes and saves them to files.

    Parameters:
    min_size (int): Minimum size of the problem (number of faculty members).
    max_size (int): Maximum size of the problem (number of faculty members).
    step_size (int): Step size for increasing problem size.
    D (int): Number of departments.
    n (list): Number of required members per department.
    output_folder (str): The folder where the generated instances will be saved.
    """
    for N in range(min_size, max_size + 1, step_size):
        print("Generating instance...")
        generate_random_instance(N, D, n, output_folder)

