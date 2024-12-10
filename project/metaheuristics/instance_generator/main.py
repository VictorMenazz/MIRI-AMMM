from instance_generator import generate_instances

if __name__ == "__main__":
    num_instances = 1 #int(input("Enter the number of instances to generate: "))
    N = 30 #int(input("Enter the number of faculty members (N): "))
    D = 4 #int(input("Enter the number of departments (D): "))
    c = 10 #int(input("Enter the total number of committee members (c): "))

    # Ensure k is valid
    if c > N:
        print("Error: Committee size cannot be larger than the number of faculty members.")
        exit(1)

    # Generate the instances
    generate_instances(num_instances, i, D, c)