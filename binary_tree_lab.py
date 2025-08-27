from typing import Optional

class TreeNode:
    def __init__(self, val: int):
        self.val = val
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None

# TODO: Implement the max_depth function
def max_depth(root: Optional[TreeNode]) -> int:
    """
    Returns the maximum depth (height) of a binary tree.
    Depth is the number of nodes along the longest path
    from the root node down to the farthest leaf node.
    An empty tree has depth 0.
    """
    if root is None:
        return 0

    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    return 1 + max(left_depth, right_depth)

# TODO: Implement the lowest_common_ancestor function
def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    Returns the lowest common ancestor (LCA) of nodes p and q in a Binary Search Tree.
    Leverages BST ordering: left < root < right.
    If p or q is the current node, that node can be the LCA of itself.
    """
    curr = root
    while curr:
        # If both targets are smaller, go left
        if p.val < curr.val and q.val < curr.val:
            curr = curr.left
        # If both targets are larger, go right
        elif p.val > curr.val and q.val > curr.val:
            curr = curr.right
        else:
            # We have split (or matched), so current node is LCA
            return curr
    # In well-formed inputs (as in the tests), we should never reach here.
    return root
