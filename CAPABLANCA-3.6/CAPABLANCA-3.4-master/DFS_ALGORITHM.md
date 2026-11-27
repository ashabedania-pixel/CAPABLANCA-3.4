# Assessment 3.6: DFS Methods in Tree - Algorithm

**Name:** John Ashley Capablanca
**Tree:** built from the last name C-A-P-A-B-L-A-N-C-A (level by level, left to right)
**Program file:** `dfstree.py`

```
                    C
                /       \
              A           P
            /   \       /   \
          A       B   L       A
         / \     /
        N   C   A
```

## What is DFS?
Depth-First Search goes as deep as possible along one branch before backtracking.
It uses recursion (the call stack) or an explicit stack.

## 1. Preorder (Root - Left - Right)
```
PREORDER(node)
  1. If node is empty, return
  2. Visit node          (record its data)
  3. PREORDER(node.left)
  4. PREORDER(node.right)
```
Result: **C - A - A - N - C - B - A - P - L - A**

## 2. Inorder (Left - Root - Right)
```
INORDER(node)
  1. If node is empty, return
  2. INORDER(node.left)
  3. Visit node
  4. INORDER(node.right)
```
Result: **N - A - C - A - A - B - C - L - P - A**

## 3. Postorder (Left - Right - Root)
```
POSTORDER(node)
  1. If node is empty, return
  2. POSTORDER(node.left)
  3. POSTORDER(node.right)
  4. Visit node
```
Result: **N - C - A - A - B - A - L - A - P - C**

## 4. Iterative DFS (stack)
```
1. Create an empty stack and push the root
2. While the stack is not empty:
     a. Pop a node and visit it
     b. Push its right child (if any)
     c. Push its left child (if any)
```

## 5. DFS Search with Path
```
FIND_PATH(node, target, path)
  1. If node is empty, return NOT FOUND
  2. Add node to path
  3. If node.data == target, return path
  4. If found in node.left or node.right, return path
  5. Otherwise remove node from path (backtrack) and return NOT FOUND
```
Example: searching **L** gives the path **C -> P -> L**.

## Complexity
- Time: O(n), since every node is visited once
- Space: O(h), where h is the tree height (recursion/stack depth)
