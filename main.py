import argparse
from dependency_manager import DependencyManager


def main():
    parser = argparse.ArgumentParser(description='Automated Dependency Manager')
    parser.add_argument('--config', type=str, required=True, help='Path to the configuration file')
    args = parser.parse_args()

    config = {}
    # Load configuration from file
    with open(args.config, 'r') as f:
        exec(f.read(), {}, config)

    manager = DependencyManager(config)
    manager.update_dependencies()


if __name__ == '__main__':
    main()