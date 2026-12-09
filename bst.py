from collections import deque

class Node:
    def __init__(self, difficulty, question, left=None, right=None):
        self.difficulty = difficulty
        self.question = question
        self.left = left
        self.right = right

class BSTree:
    # Constructor
    def __init__(self, root=None):
        self.root = root
    
    # Clear the tree
    def clear(self):
        self.root = None

    # Insert a Node with a given key into the tree
    def insert(self, difficulty, question):
        self.root = self._insert(self.root, difficulty, question)

    # Helper function for insert
    def _insert(self, root, difficulty, question):
        if root is None:
            return Node(difficulty, question)
        
        if difficulty < root.difficulty:
            root.left = self._insert(root.left, difficulty, question)
        else:
            root.right = self._insert(root.right, difficulty, question)
        
        return root
    
    def search_range(self, min_diff, max_diff):
        results = []
        self._search_range(self.root, min_diff, max_diff, results)
        return results

    def _search_range(self, root, min_diff, max_diff, results):
        if root is None:
            return
        
        if root.difficulty > min_diff:
            self._search_range(root.left, min_diff, max_diff, results)

        if min_diff <= root.difficulty <= max_diff:
            results.append(root.question)
    
        if root.difficulty < max_diff:
            self._search_range(root.right, min_diff, max_diff, results)

        return results

    # Inorder traversal
    def inorder(self):
        return self._inorder(self.root)

    # Helper function for inorder
    def _inorder(self, root):
        if not root:
            return []

        return (
            self._inorder(root.left) + 
            [root.difficulty] + 
            self._inorder(root.right))