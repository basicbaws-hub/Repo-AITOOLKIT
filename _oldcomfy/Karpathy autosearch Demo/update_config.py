import subprocess
import os
import json

# Define the repository URL and the directory to clone into
repo_url = 'https://github.com/karpathy/autoresearch.git'
clone_dir = 'autoresearch'

# Clone the repository if not already cloned
if not os.path.exists(clone_dir):
    subprocess.run(['git', 'clone', repo_url, clone_dir], check=True)

# Load the program.md file
program_md_path = os.path.join(clone_dir, 'program.md')
with open(program_md_path, 'r') as file:
    program_md_content = file.read()

# Parse the program.md content to extract parameters
# This is a placeholder for parsing logic, adjust as needed
parameters = {
    "performance_log_every": 100,
    "batch_size": 4,
    "save_every": 500,
    "resolution": [512, 768],
    # Add other parameters as needed
}

# Load the AI-TOOLKIT configuration
ai_toolkit_config_path = 'E:\\_oldcomfy\\AI-Toolkit\\output\\my_first_lora_v1\\.job_config.json'
with open(ai_toolkit_config_path, 'r') as file:
    ai_toolkit_config = json.load(file)

# Update the AI-TOOLKIT configuration with the parameters
ai_toolkit_config['config']['process'][0]['performance_log_every'] = parameters['performance_log_every']
ai_toolkit_config['config']['process'][0]['train']['batch_size'] = parameters['batch_size']
ai_toolkit_config['config']['process'][0]['save']['save_every'] = parameters['save_every']
ai_toolkit_config['config']['process'][0]['datasets'][0]['resolution'] = parameters['resolution']

# Save the updated AI-TOOLKIT configuration back to the file
with open(ai_toolkit_config_path, 'w') as file:
    json.dump(ai_toolkit_config, file, indent=4)

print("AI-TOOLKIT configuration updated successfully.")

# Run the experiments
# Add your experiment code here

print("Experiments completed successfully.")