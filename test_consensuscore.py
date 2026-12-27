# test_consensuscore.py
"""
Tests for ConsensusCore module.
"""

import unittest
from consensuscore import ConsensusCore

class TestConsensusCore(unittest.TestCase):
    """Test cases for ConsensusCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusCore()
        self.assertIsInstance(instance, ConsensusCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
