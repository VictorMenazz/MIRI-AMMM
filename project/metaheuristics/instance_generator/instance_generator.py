import os
import numpy as np
import random

def generate_random_instance(instance_id, N, D, c, output_folder):
    """
    instance_id: number of instance to generate
    N (int): Number of faculty members.
    D (int): Number of departments.
    c (int): Total number of members required for the committee.
    output_folder (str): The folder where the generated instance will be saved.
    """
    # Rand distribute committee members across depts
    n = [0] * D
    remaining = c
    for i in range(D):
        if i == D - 1:
            n[i] = remaining
        else:
            n[i] = random.randint(1, max(1, remaining - (D - i - 1)))  # at least one member per department
            remaining -= n[i]

    # Generate department assignments
    d = []
    for i in range(N):
        d.append(random.randint(1, D))  # randomly assign dept to each member

    # Generate compatibility matrix (m)
    m = np.random.rand(N, N)  # rand between 0 and 1
    np.fill_diagonal(m, 1)  # self-compatibility
    for i in range(N):
        for j in range(i + 1, N):
            m[j][i] = m[i][j]  # matrix symmetric
            if m[i][j] < 0.15:  # low compatibility case is respected
                m[i][j] = random.uniform(0.85, 1.0)

    # Save instance to a .dat file
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    instance_filename = f"{output_folder}/instance_{instance_id}_N{N}_D{D}_c{c}.dat"

    with open(instance_filename, "w") as f:
        f.write(f"D = {D};\n")
        f.write(f"n = [ {' '.join(map(str, n))} ];\n\n")
        f.write(f"N = {N};\n")
        f.write(f"d = [ {' '.join(map(str, d))} ];\n")
        f.write("m = [\n")
        for row in m:
            f.write("    [ " + " ".join(f"{x:.2f}" for x in row) + " ]\n")
        f.write("];\n")

    print(f"Instance {instance_id} generated and saved as {instance_filename}")

def generate_instances(num_instances, N, D, c, output_folder="generated_instances"):
    for instance_id in range(1, num_instances + 1):
        generate_random_instance(instance_id, N, D, c, output_folder)
