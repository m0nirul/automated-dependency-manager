import json
import os

class DependencyManager:
    def __init__(self, config_file='config.json'):
        self.config_file = config_file
        self.dependencies = self._load_dependencies()

    def _load_dependencies(self):
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {}

    def add_dependency(self, name, version):
        self.dependencies[name] = version
        self._save_dependencies()

    def update_dependency(self, name, version):
        if name in self.dependencies:
            self.dependencies[name] = version
            self._save_dependencies()
        else:
            raise ValueError(f'Dependency {name} not found')

    def remove_dependency(self, name):
        if name in self.dependencies:
            del self.dependencies[name]
            self._save_dependencies()
        else:
            raise ValueError(f'Dependency {name} not found')

    def _save_dependencies(self):
        with open(self.config_file, 'w') as f:
            json.dump(self.dependencies, f, indent=4)

    def get_dependencies(self):
        return self.dependencies