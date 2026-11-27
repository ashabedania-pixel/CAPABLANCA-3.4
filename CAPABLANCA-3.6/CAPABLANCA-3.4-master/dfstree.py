r"""
dfstree.py
Assessment 3.6: DFS Methods in Tree
Tree built from the last name  C A P A B L A N C A  (level by level, left to right)

                    C                     level 0
                /       \
              A           P               level 1
            /   \       /   \
          A       B   L       A           level 2
         / \     /
        N   C   A                         level 3

DFS = Depth-First Search: go as deep as possible down one branch,
      then backtrack. Recursion (or a stack) keeps track of where to return.

Three DFS methods:
    Preorder   : Root  - Left  - Right
    Inorder    : Left  - Root  - Right
    Postorder  : Left  - Right - Root
"""
from collections import deque

LAST_NAME = "CAPABLANCA"


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class DFSTree:
    def __init__(self):
        self.root = None

    def build(self, values):
        """Build the tree level by level, left to right."""
        if not values:
            return
        self.root = Node(values[0])
        queue = deque([self.root])
        i = 1
        while queue and i < len(values):
            current = queue.popleft()
            if i < len(values):
                current.left = Node(values[i])
                queue.append(current.left)
                i += 1
            if i < len(values):
                current.right = Node(values[i])
                queue.append(current.right)
                i += 1

    # ---------- DFS: recursive ----------
    def preorder(self, node, order):          # Root - Left - Right
        if node:
            order.append(node.data)
            self.preorder(node.left, order)
            self.preorder(node.right, order)
        return order

    def inorder(self, node, order):           # Left - Root - Right
        if node:
            self.inorder(node.left, order)
            order.append(node.data)
            self.inorder(node.right, order)
        return order

    def postorder(self, node, order):         # Left - Right - Root
        if node:
            self.postorder(node.left, order)
            self.postorder(node.right, order)
            order.append(node.data)
        return order

    # ---------- DFS: iterative (explicit stack) ----------
    def preorder_iterative(self):
        order = []
        if self.root is None:
            return order
        stack = [self.root]
        while stack:
            node = stack.pop()
            order.append(node.data)
            if node.right:                    # push right first so left is popped first
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return order

    # ---------- DFS: search with path ----------
    def find_path(self, node, target, path):
        """Return the root-to-target path using DFS, or None if not found."""
        if node is None:
            return None
        path.append(node.data)
        if node.data == target:
            return path
        if (self.find_path(node.left, target, path) or
                self.find_path(node.right, target, path)):
            return path
        path.pop()                            # dead end: backtrack
        return None

    def height(self, node):
        if node is None:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))


def main():
    tree = DFSTree()
    tree.build(list(LAST_NAME))

    print(f"DFS METHODS IN TREE - {LAST_NAME}")
    print("Preorder  (Root-Left-Right) :", " - ".join(tree.preorder(tree.root, [])))
    print("Inorder   (Left-Root-Right) :", " - ".join(tree.inorder(tree.root, [])))
    print("Postorder (Left-Right-Root) :", " - ".join(tree.postorder(tree.root, [])))
    print("Preorder using a stack      :", " - ".join(tree.preorder_iterative()))
    print("Tree height                 :", tree.height(tree.root))

    target = "L"
    path = tree.find_path(tree.root, target, [])
    if path:
        print(f"DFS search '{target}'            : Found! Path = {' -> '.join(path)}")
    else:
        print(f"DFS search '{target}'            : Not found")


if __name__ == "__main__":
    main()
