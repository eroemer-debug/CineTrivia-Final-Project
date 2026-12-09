import unittest
from hash_table import Hash_Table

class TestHash_Table(unittest.TestCase):
    def setUp(self):
        self.hash_table = Hash_Table()

    def test_insert_and_search(self):
        self.hash_table.insert(1, "Answer 1")
        self.hash_table.insert(2, "Answer 2")
        self.hash_table.insert(3, "Answer 3")
        self.assertEqual(self.hash_table.search(1), "Answer 1")
        self.assertEqual(self.hash_table.search(2), "Answer 2")
        self.assertEqual(self.hash_table.search(3), "Answer 3")
    
    def test_update_key(self):
        self.hash_table.insert(1, "Answer 1")
        self.hash_table.insert(1, "Updated Answer 1")
        self.assertEqual(self.hash_table.search(1), "Updated Answer 1")
    
    def test_automatic_resize(self):
        for i in range(20):  # Insert more than initial capacity to trigger resize
            self.hash_table.insert(f"Q_{i}", f"Answer {i}")
        
        self.assertEqual(self.hash_table.capacity, 44)
            
        for i in range(20):
            self.assertEqual(self.hash_table.search(f"Q_{i}"), f"Answer {i}")
    
if __name__ == '__main__':
    unittest.main()