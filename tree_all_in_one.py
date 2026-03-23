"""
樹結構完整實現 - 整合版本
Rooted Tree、Binary Tree、Tree Traversal

包括：樹節點、有根樹、二元樹及所有遍歷方式
"""


# ============================================================================
# 第一部分：樹節點定義
# ============================================================================

class TreeNode:
    """通用樹節點 - 可有多個子節點"""
    def __init__(self, value):
        self.value = value
        self.children = []
    
    def add_child(self, child):
        self.children.append(child)


class BinaryTreeNode:
    """二元樹節點 - 只有左右兩個子節點"""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ============================================================================
# 第二部分：有根樹 (Rooted Tree)
# ============================================================================

class RootedTree:
    """有根樹 - 由一個根節點和多個子樹組成"""
    
    def __init__(self, root_value):
        self.root = TreeNode(root_value)
    
    def insert(self, parent_value, child_value):
        """在父節點下插入子節點"""
        parent = self._find(self.root, parent_value)
        if parent:
            parent.add_child(TreeNode(child_value))
            return True
        return False
    
    def _find(self, node, value):
        """使用廣度優先搜尋查找節點"""
        if node.value == value:
            return node
        queue = [node]
        while queue:
            n = queue.pop(0)
            if n.value == value:
                return n
            queue.extend(n.children)
        return None
    
    def get_height(self):
        """獲取樹的高度"""
        return self._height(self.root)
    
    def _height(self, node):
        if not node.children:
            return 0
        return 1 + max(self._height(child) for child in node.children)
    
    def get_depth(self, value):
        """獲取節點的深度"""
        return self._depth(self.root, value, 0)
    
    def _depth(self, node, value, d):
        if node.value == value:
            return d
        for child in node.children:
            result = self._depth(child, value, d + 1)
            if result != -1:
                return result
        return -1
    
    def get_total_nodes(self):
        """獲取樹中的節點總數"""
        return self._count(self.root)
    
    def _count(self, node):
        return 1 + sum(self._count(child) for child in node.children)
    
    def get_leaves(self):
        """獲取所有葉節點"""
        leaves = []
        self._collect_leaves(self.root, leaves)
        return leaves
    
    def _collect_leaves(self, node, leaves):
        if not node.children:
            leaves.append(node.value)
        else:
            for child in node.children:
                self._collect_leaves(child, leaves)
    
    def preorder_traversal(self):
        """前序遍歷：根 -> 左子樹 -> 右子樹"""
        result = []
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node, result):
        result.append(node.value)
        for child in node.children:
            self._preorder(child, result)
    
    def postorder_traversal(self):
        """後序遍歷：左子樹 -> 右子樹 -> 根"""
        result = []
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node, result):
        for child in node.children:
            self._postorder(child, result)
        result.append(node.value)
    
    def level_order_traversal(self):
        """層序遍歷：按層級從上到下"""
        result = []
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            result.append(node.value)
            queue.extend(node.children)
        return result


# ============================================================================
# 第三部分：二元樹 (Binary Tree)
# ============================================================================

class BinaryTree:
    """二元樹 - 每個節點最多有兩個子節點"""
    
    def __init__(self, root_value=None):
        self.root = BinaryTreeNode(root_value) if root_value else None
    
    def insert_level_order(self, values):
        """使用層序方式插入值列表"""
        if not values:
            return
        self.root = BinaryTreeNode(values[0])
        queue = [self.root]
        i = 1
        while queue and i < len(values):
            node = queue.pop(0)
            if i < len(values) and values[i] is not None:
                node.left = BinaryTreeNode(values[i])
                queue.append(node.left)
            i += 1
            if i < len(values) and values[i] is not None:
                node.right = BinaryTreeNode(values[i])
                queue.append(node.right)
            i += 1
    
    def get_height(self):
        """獲取樹的高度"""
        return self._height(self.root)
    
    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))
    
    def get_total_nodes(self):
        """獲取節點總數"""
        return self._count(self.root)
    
    def _count(self, node):
        if node is None:
            return 0
        return 1 + self._count(node.left) + self._count(node.right)
    
    def get_leaves(self):
        """獲取所有葉節點"""
        leaves = []
        self._collect_leaves(self.root, leaves)
        return leaves
    
    def _collect_leaves(self, node, leaves):
        if node is None:
            return
        if node.left is None and node.right is None:
            leaves.append(node.value)
        else:
            self._collect_leaves(node.left, leaves)
            self._collect_leaves(node.right, leaves)
    
    def is_full_binary_tree(self):
        """檢查是否為滿二元樹"""
        return self._is_full(self.root)
    
    def _is_full(self, node):
        if node is None:
            return True
        if node.left is None and node.right is None:
            return True
        if node.left and node.right:
            return self._is_full(node.left) and self._is_full(node.right)
        return False
    
    def is_complete_binary_tree(self):
        """檢查是否為完全二元樹"""
        if self.root is None:
            return True
        return self._is_complete(self.root, 0, self.get_total_nodes())
    
    def _is_complete(self, node, idx, count):
        if node is None:
            return True
        if idx >= count:
            return False
        return (self._is_complete(node.left, 2 * idx + 1, count) and
                self._is_complete(node.right, 2 * idx + 2, count))
    
    # ===== 深度優先遍歷 (DFS) =====
    
    def preorder_traversal(self):
        """前序遍歷：根 -> 左 -> 右"""
        result = []
        self._preorder(self.root, result)
        return result
    
    def _preorder(self, node, result):
        if node is None:
            return
        result.append(node.value)
        self._preorder(node.left, result)
        self._preorder(node.right, result)
    
    def inorder_traversal(self):
        """中序遍歷：左 -> 根 -> 右"""
        result = []
        self._inorder(self.root, result)
        return result
    
    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.value)
        self._inorder(node.right, result)
    
    def postorder_traversal(self):
        """後序遍歷：左 -> 右 -> 根"""
        result = []
        self._postorder(self.root, result)
        return result
    
    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.value)
    
    # ===== 廣度優先遍歷 (BFS) =====
    
    def level_order_traversal(self):
        """層序遍歷：按層級從上到下"""
        if self.root is None:
            return []
        result = []
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            result.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result


# ============================================================================
# 第四部分：演示和測試
# ============================================================================

def demo_rooted_tree():
    """演示有根樹"""
    print("\n【有根樹演示】")
    
    tree = RootedTree("A")
    tree.insert("A", "B")
    tree.insert("A", "C")
    tree.insert("B", "D")
    tree.insert("B", "E")
    tree.insert("C", "F")
    
    print(f"  節點：{tree.get_total_nodes()} | 高：{tree.get_height()} | 葉：{tree.get_leaves()}")
    print(f"  前序：{tree.preorder_traversal()}")
    print(f"  後序：{tree.postorder_traversal()}")
    print(f"  層序：{tree.level_order_traversal()}")


def demo_binary_tree():
    """演示二元樹"""
    print("\n【二元樹演示】")
    
    tree = BinaryTree()
    tree.insert_level_order([1, 2, 3, 4, 5, 6, 7])
    
    print(f"  節點：{tree.get_total_nodes()} | 高：{tree.get_height()} | 葉：{tree.get_leaves()}")
    print(f"  滿樹：{tree.is_full_binary_tree()} | 完全：{tree.is_complete_binary_tree()}")
    print(f"  前序：{tree.preorder_traversal()}")
    print(f"  中序：{tree.inorder_traversal()}")
    print(f"  後序：{tree.postorder_traversal()}")
    print(f"  層序：{tree.level_order_traversal()}")


def demo_incomplete_tree():
    """演示不完全的二元樹"""
    print("\n【不完全二元樹演示】")
    
    tree = BinaryTree()
    tree.root = BinaryTreeNode(10)
    tree.root.left = BinaryTreeNode(5)
    tree.root.right = BinaryTreeNode(15)
    tree.root.left.left = BinaryTreeNode(3)
    tree.root.left.right = BinaryTreeNode(7)
    tree.root.right.right = BinaryTreeNode(20)
    
    print(f"  節點：{tree.get_total_nodes()} | 高：{tree.get_height()} | 葉：{tree.get_leaves()}")
    print(f"  滿樹：{tree.is_full_binary_tree()} | 完全：{tree.is_complete_binary_tree()}")
    print(f"  中序：{tree.inorder_traversal()}")


def demo_bst():
    """演示二元搜尋樹特性"""
    print("\n【二元搜尋樹 - 中序得排序】")
    
    tree = BinaryTree()
    tree.insert_level_order([10, 5, 15, 2, 7, 12, 20])
    
    print(f"  前序：{tree.preorder_traversal()}")
    print(f"  中序：{tree.inorder_traversal()} ← 已排序！")
    print(f"  層序：{tree.level_order_traversal()}")


def run_basic_tests():
    """運行基礎測試"""
    print("\n【基礎測試】")
    
    rt = RootedTree("root")
    rt.insert("root", "a")
    rt.insert("root", "b")
    assert rt.get_total_nodes() == 3
    assert rt.get_height() == 1
    
    bt = BinaryTree()
    bt.insert_level_order([1, 2, 3])
    assert bt.get_total_nodes() == 3
    assert bt.get_height() == 1
    
    bt = BinaryTree()
    bt.insert_level_order([1, 2, 3, 4, 5])
    assert len(bt.preorder_traversal()) == 5
    
    bt = BinaryTree()
    bt.insert_level_order([1, 2, 3, 4, 5, 6, 7])
    assert bt.is_full_binary_tree()
    assert bt.is_complete_binary_tree()
    
    print("  ✓ 有根樹、二元樹、遍歷、樹類型 - 全部通過")


# ============================================================================
# 主程式
# ============================================================================

if __name__ == "__main__":
    print("\n樹結構完整實現 - Rooted Tree、Binary Tree、Tree Traversal\n")
    
    demo_rooted_tree()
    demo_binary_tree()
    demo_incomplete_tree()
    demo_bst()
    
    run_basic_tests()
    
    print("\n✅ 全部完成！\n")
