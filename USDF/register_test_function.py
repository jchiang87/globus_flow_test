import globus_compute_sdk

# Test function when workers are deployed outside of the container
def test(weekly=None):
    """
    Test function that will load the LSST/Desc environment and print
    the location of the python executable from within the container.

    Argument
    --------
        weekly (str) : weekly version to run from CVMFS
    """

    # Import the necessary python packages
    import subprocess

    # Make sure the sif_sing_path is a string
    if not isinstance(weekly, str):
        return "Error: 'weekly' parameter should be provided as a string."

    # Define all commands that need to be executed in the container
    # This needs to be hardcoded or vetted (no arbitrary code execution)
    commands = f"""
    source /cvmfs/sw.lsst.eu/almalinux-x86_64/lsst_distrib/{weekly}/loadLSST.bash
    setup lsst_distrib
    eups list lsst_distrib
    command -v python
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

    # Define the Apptainer command to be executed on the compute node
    one_line_command = " && ".join(line.strip() for line in commands.strip().splitlines() if line.strip())

    # Execute the command lines
    try:
        result = subprocess.run(one_line_command, **kwargs)
    except subprocess.CalledProcessError as e:
        return f"Error: {e}"

    # Return command line output
    return result.stdout


# Creating Globus Compute client
gcc = globus_compute_sdk.Client()

# # Register the function
COMPUTE_FUNCTION_ID = gcc.register_function(test)

# # Write function UUID in a file
uuid_file_name = "uuid_test_function.txt"
with open(uuid_file_name, "w") as file:
    file.write(COMPUTE_FUNCTION_ID)
    file.write("\n")
file.close()

# # End of script
print(f"Function registered with UUID - {COMPUTE_FUNCTION_ID}")
print(f"The UUID is stored in {uuid_file_name}.\n")
