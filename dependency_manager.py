import os
import subprocess
import json

class DependencyManager:
    def __init__(self, config_file):
        self.config = self.load_config(config_file)

    def load_config(self, config_file):
        with open(config_file, 'r') as file:
            return json.load(file)

    def update_dependencies(self, project_type):
        if project_type == 'javascript':
            self.update_javascript_dependencies()
        elif project_type == 'python':
            self.update_python_dependencies()
        # Add more project types as needed

    def update_javascript_dependencies(self):
        try:
            subprocess.run(['npm', 'update'], check=True)
            print('JavaScript dependencies updated successfully.')
        except subprocess.CalledProcessError as e:
            print(f'Error updating JavaScript dependencies: {e}')

    def update_python_dependencies(self):
        try:
            subprocess.run(['pip', 'install', '--upgrade', '-r', 'requirements.txt'], check=True)
            print('Python dependencies updated successfully.')
        except subprocess.CalledProcessError as e:
            print(f'Error updating Python dependencies: {e}')
