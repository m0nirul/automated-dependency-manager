import logging
import sys
from dependency_manager import DependencyManager




logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')



def main():
    try:
        logging.info('Starting dependency manager...')
        manager = DependencyManager()
        manager.run()
        logging.info('Dependency manager finished successfully.')
    except Exception as e:
        logging.error('An error occurred: %s', str(e))
        sys.exit(1)



if __name__ == '__main__':
    main()