from instance_generator import generate_instances

if __name__ == "__main__":
    num_instances = int(input("Enter the number of instances to generate: "))
    N = int(input("Enter the number of faculty members (N): "))
    D = int(input("Enter the number of departments (D): "))
    c = int(input("Enter the total number of committee members (c): "))

    # Ensure k is valid
    if c > N:
        print("Error: Committee size cannot be larger than the number of faculty members.")
        exit(1)

    # Generate the instances
    generate_instances(num_instances, N, D, c)