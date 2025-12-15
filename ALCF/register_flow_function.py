import globus_compute_sdk

# Test function when workers are deployed outside of the container
def test(singularity_image=None, local_host_base_path=None, remote_host_base_path=None):
    import subprocess
    import uuid
    import os

    # Create a unique output folder name
    output_folder_name = f"test_repo_{str(uuid.uuid4())}"

    # Build the full path of the output folder from the HPC's filesystem perspective
    full_output_path = os.path.join(remote_host_base_path, output_folder_name)

    commands = f"""
    export OMP_NUM_THREADS=8
    source /opt/lsst/software/stack/loadLSST.bash
    setup lsst_distrib
    mkdir {full_output_path}
    echo $(command -v python) > {full_output_path}/python_path.txt
    eups list lsst_distrib > {full_output_path}/lsst_distrib_version.txt
    """
    # Define subprocess arguments
    kwargs = {
        "shell": True,
        "check": True,
        "text": True,
        "stdout": subprocess.PIPE,
        "stderr": subprocess.PIPE,
        "executable": "/bin/bash"
    }
    one_line_command = " && ".join(line.strip() for line in commands.strip().splitlines() if line.strip())
    apptainer_command = f"apptainer exec --fakeroot -B {remote_host_base_path}:{remote_host_base_path} {singularity_image} bash -c '{one_line_command}'"

    try:
        result = subprocess.run(apptainer_command, **kwargs)
    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(f"Error: {e}")

    # Return command line output
    if not output_folder_name.endswith("/"):
        output_folder_name += "/"
    return (os.path.join(remote_host_base_path[len("/home"):], output_folder_name),
            os.path.join(local_host_base_path, output_folder_name))


gcc = globus_compute_sdk.Client()

# Register the function
COMPUTE_FUNCTION_ID = gcc.register_function(test)

# Write function UUID in a file
uuid_file_name = "uuid_flow_function.txt"
with open(uuid_file_name, "w") as file:
    file.write(COMPUTE_FUNCTION_ID)
    file.write("\n")
file.close()

# End of script
print(f"\Function registered with UUID - {COMPUTE_FUNCTION_ID}")
print(f"The UUID is stored in {uuid_file_name}.\n")
