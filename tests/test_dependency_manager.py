import unittest

from dependency_manager import DependencyManager

class TestDependencyManager(unittest.TestCase):
    def setUp(self):
        self.manager = DependencyManager()

    def test_init(self):
        self.assertIsNotNone(self.manager)

    def test_add_dependency(self):
        self.manager.add_dependency('requests', '2.26.0')
        self.assertIn('requests', self.manager.dependencies)

    def test_update_dependency(self):
        self.manager.add_dependency('requests', '2.26.0')
        self.manager.update_dependency('requests', '2.27.0')
        self.assertEqual(self.manager.dependencies['requests'], '2.27.0')

    def test_remove_dependency(self):
        self.manager.add_dependency('requests', '2.26.0')
        self.manager.remove_dependency('requests')
        self.assertNotIn('requests', self.manager.dependencies)

if __name__ == '__main__':
    unittest.main()