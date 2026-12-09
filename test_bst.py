import unittest
from bst import BSTree

class TestBSTree(unittest.TestCase):
    def setUp(self):
        self.bst = BSTree()
    
    def test_insert_and_inorder(self):
        self.bst.insert(5, "Question 5")
        self.bst.insert(20, "Question 20")
        self.bst.insert(100, "Question 100")
        self.bst.insert(45, "Question 45")
        self.assertEqual(self.bst.inorder(), [5, 20, 45, 100])

    def test_search_range(self):
        self.bst.insert(5, "Question 5")
        self.bst.insert(20, "Question 20")
        self.bst.insert(100, "Question 100")
        self.bst.insert(45, "Question 45")
        results = self.bst.search_range(15, 50)
        self.assertEqual(results, ["Question 20", "Question 45"])
    
if __name__ == '__main__':
    unittest.main()