from instance_generator import generate_multiple_instances

if __name__ == "__main__":
    min_size = 8  # Starting number of faculty members
    max_size = 100  # Maximum number of faculty members
    step_size = 8  # Increase the size by 8 each time
    D = 2  # Number of departments
    n = [3, 3]  # Required members per department
    output_folder = "generated_instances"  # Folder where the instances will be saved

    generate_multiple_instances(min_size, max_size, step_size, D, n, output_folder)