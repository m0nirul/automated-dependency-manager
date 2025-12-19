import unittest
from dependency_manager import DependencyManager


class TestDependencyManager(unittest.TestCase):
    def setUp(self):
        self.config = {
            'dependencies': {
                'package1': '1.0.0',
                'package2': '2.0.0'
            }
        }
        self.manager = DependencyManager(self.config)

    def test_resolve_conflicts(self):
        # Mock conflicts
        self.manager.find_conflicts = lambda: ['conflict1', 'conflict2']
        self.manager.resolve_conflicts()
        # Check if conflicts are resolved
        self.assertTrue(self.manager.resolve_conflicts_in_dependencies.called)

    def test_no_conflicts(self):
        # No conflicts scenario
        self.manager.find_conflicts = lambda: []
        self.manager.resolve_conflicts()
        # Check if no conflicts are logged
        self.assertFalse(self.manager.resolve_conflicts_in_dependencies.called)

if __name__ == '__main__':
    unittest.main()