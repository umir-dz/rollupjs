# test_rollupjs.py
"""
Tests for rollupjs module.
"""

import unittest
from rollupjs import rollupjs

class Testrollupjs(unittest.TestCase):
    """Test cases for rollupjs class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = rollupjs()
        self.assertIsInstance(instance, rollupjs)
        
    def test_run_method(self):
        """Test the run method."""
        instance = rollupjs()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
