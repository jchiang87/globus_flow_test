from globus_sdk import SpecificFlowClient, UserApp
from dotenv import load_dotenv
import os

# Public Globus thick client for authentication
AUTH_CLIENT_ID = "f818e8c5-61ba-4f70-8237-a8e69f266ae7"

# Load UUIDs
load_dotenv()
ENDPOINT_ID = os.getenv("ENDPOINT_ID")
FUNCTION_ID = os.getenv("FUNCTION_ID")
SINGULARITY_IMAGE = os.getenv("SINGULARITY_IMAGE")
FLOW_ID = os.getenv("FLOW_ID")
SOURCE_ID = os.getenv("SOURCE_ID")
SOURCE_PATH = os.getenv("SOURCE_PATH")
DESTINATION_ID = os.getenv("DESTINATION_ID")
DESTINATION_PATH = os.getenv("DESTINATION_PATH")
LOCAL_HOST_BASE_PATH = os.getenv("LOCAL_HOST_BASE_PATH")
REMOTE_HOST_BASE_PATH = os.getenv("REMOTE_HOST_BASE_PATH")

# Error if env variables are not set
if not ENDPOINT_ID: raise EnvironmentError("ENDPOINT_ID environment variable is not set.")
if not FUNCTION_ID: raise EnvironmentError("FUNCTION_ID environment variable is not set.")
if not SINGULARITY_IMAGE: raise EnvironmentError("SINGULARITY_IMAGE environment variable is not set.")
if not FLOW_ID: raise EnvironmentError("FLOW_ID environment variable is not set.")
if not SOURCE_ID: raise EnvironmentError("SOURCE_ID environment variable is not set.")
if not SOURCE_PATH: raise EnvironmentError("SOURCE_PATH environment variable is not set.")
if not DESTINATION_ID: raise EnvironmentError("DESTINATION_ID environment variable is not set.")
if not DESTINATION_PATH: raise EnvironmentError("DESTINATION_PATH environment variable is not set.")
if not LOCAL_HOST_BASE_PATH: raise EnvironmentError("LOCAL_HOST_BASE_PATH environment variable is not set.")
if not REMOTE_HOST_BASE_PATH: raise EnvironmentError("REMOTE_HOST_BASE_PATH environment variable is not set.")

# Define flow input to customize the workflow
flow_input = {
    "input": {
        "source": {
            "id": SOURCE_ID, # Guest Collection UUID for your source transfer endpoint
            "path": SOURCE_PATH # Path to the folder where the input files are (from the base of the collection)
                                # Needs to end with "/"
        },
        "destination": {
            "id": DESTINATION_ID, # Guest Collection UUID for your destination transfer endpoint
            "path": DESTINATION_PATH # Path where the folder will be transfered to (from the base of the collection)
                                     # Needs to end with "/"
        },
        "compute": {
            "endpoint": ENDPOINT_ID, # Globus Compute endpoint UUID for the computation
            "function": FUNCTION_ID, # Globus Compute function UUID for the computation
            "arguments": {
                "singularity_image": SINGULARITY_IMAGE,
                "local_host_base_path": LOCAL_HOST_BASE_PATH,
                "remote_host_base_path": REMOTE_HOST_BASE_PATH
            }
        }
    }
}

# Create authenticated Flows client
# NOTE: This can be changed to use client's secrets to avoid having to authenticate
specific_flow_client = SpecificFlowClient(
    flow_id=FLOW_ID,
    app=UserApp(
        client_id=AUTH_CLIENT_ID,
        app_name="lsst-dest-flow-app"
    )
)

# Start the flow
run = specific_flow_client.run_flow(
    body=flow_input,
    label="LSST-DESC-test"
)

# Collect the run UUID
run_id = run["run_id"]
print(f"\nRun ID: {run_id}")
print(f"Check status at: https://app.globus.org/runs/{run_id}/logs\n")
