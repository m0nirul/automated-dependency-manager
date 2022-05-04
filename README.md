# Automated Dependency Manager

A CLI tool to automate dependency management across multiple projects.

## Installation

1. Clone the repository:
	git clone https://github.com/yourusername/automated-dependency-manager.git
2. Navigate to the project directory:
	cd automated-dependency-manager
3. Install dependencies:
	pip install -r requirements.txt

## Usage

### Add Dependency

	python main.py add <dependency> --project <project_path>

### Remove Dependency

	python main.py remove <dependency> --project <project_path>

### Update Dependency

	python main.py update <dependency> --project <project_path>

### Check for Conflicts

	python main.py check --project <project_path>
