# 樹狀結構之實作與分析：有根樹、二元樹與遍歷演算法
Implementation and Analysis of Tree Structures: Rooted Tree, Binary Tree, and Traversal Algorithm

## 題目目標

建立自訂樹類別與二元樹類別，完整實作有根樹（Rooted Tree）與二元樹（Binary Tree）的基本操作，並分析每個操作的時間複雜度。

---

## 我設計的資料結構：樹（Tree）

本作業使用物件導向設計實現樹結構，包含兩個核心資料結構：

### 1. **有根樹（RootedTree，FIFO 型增長）**

- `TreeNode`：每個節點可包含多個子節點
  - `value`：節點值
  - `children`：子節點列表
  
- **核心操作**：
  1. `insert(parent_value, child_value)`：在指定父節點下插入子節點（BFS 層序方式）
  2. `find_node(value)`：查找指定值的節點
  3. `get_total_nodes()`：計算樹的節點總數
  4. `get_height()`：計算樹的高度
  5. `get_depth(value)`：獲取節點相對於根的深度
  6. `get_leaves()`：獲取所有葉節點
  7. `get_subtree_size(value)`：獲取子樹大小
  8. `preorder_traversal()`：前序遍歷（根→左→右）
  9. `postorder_traversal()`：後序遍歷（左→右→根）
  10. `level_order_traversal()`：層序遍歷（BFS）

### 2. **二元樹（BinaryTree，每節點最多 2 個子節點）**

- `BinaryTreeNode`：每個節點最多包含左右兩個子節點
  - `value`：節點值
  - `left`：左子節點
  - `right`：右子節點

- **核心操作**：
  1. `insert_level_order(values)`：根據列表層序插入多個值
  2. `find_node(value)`：查找指定值的節點
  3. `get_total_nodes()`：計算節點總數
  4. `get_height()`：計算樹的高度
  5. `get_leaves()`：獲取所有葉節點
  6. `is_full_binary_tree()`：判斷是否為滿二元樹（所有節點有 0 或 2 個子節點）
  7. `is_complete_binary_tree()`：判斷是否為完全二元樹（最後一層靠左填滿）
  8. `preorder_traversal()`：前序遍歷
  9. `inorder_traversal()`：中序遍歷（左→根→右，對 BST 得排序序列）
  10. `postorder_traversal()`：後序遍歷
  11. `level_order_traversal()`：層序遍歷

---

## 操作流程（高階）

1. 初始化：創建 `RootedTree` 或 `BinaryTree` 對象
2. 構建樹結構：使用 `insert()` 或 `insert_level_order()` 添加節點
3. 查詢節點：使用 `find_node()` 定位指定節點
4. 獲取樹的信息：透過 `get_height()`, `get_total_nodes()`, `get_leaves()` 等方法
5. 檢驗樹的性質：對於二元樹，使用 `is_full_binary_tree()`, `is_complete_binary_tree()`
6. 遍歷樹：使用四種遍歷方式獲取所有節點
7. 展示結果：透過 `demo_*()` 函數進行完整示範

---

## 時間複雜度分析

令輸入大小為 $n$（樹內節點數量）。

### 1) Insert（插入）

- **有根樹**：使用 BFS 查找父節點後插入，時間為 $O(n)$
- **二元樹**：層序插入時需遍歷至插入位置，時間為 $O(n)$

### 2) Find Node（查找）

- 使用 BFS 或 DFS 查找目標節點
- 最佳情況：$O(1)$（根節點即為目標）
- 最壞情況：$O(n)$（需遍歷整棵樹）
- 平均情況：$O(n)$

### 3) Get Height（計算高度）

- 遞迴訪問所有節點計算最大深度
- 時間：$O(n)$
- 空間：$O(h)$（遞迴堆疊深度）

### 4) Get Total Nodes（計算節點數）

- 遍歷整棵樹計數
- 時間：$O(n)$
- 空間：$O(h)$

### 5) Preorder / Postorder / Inorder Traversal（前、後、中序遍歷）

- 訪問每個節點恰好一次
- 時間：$O(n)$
- 空間：$O(h)$（遞迴堆疊）

### 6) Level Order Traversal（層序遍歷）

- 使用佇列進行 BFS
- 時間：$O(n)$
- 空間：$O(w)$（樹的最大寬度）

### 7) Is Full / Complete Binary Tree（驗證滿樹/完全樹）

- 遍歷整棵樹檢查性質
- 時間：$O(n)$
- 空間：$O(h)$

### 綜合複雜度

| 操作 | 時間複雜度 | 空間複雜度 | 備註 |
|------|-----------|----------|------|
| `insert()` | $O(n)$ | $O(h)$ | 需查找父節點 |
| `find_node()` | $O(n)$ | $O(h)$ | 最壞情況遍歷整棵樹 |
| `get_height()` | $O(n)$ | $O(h)$ | 遞迴計算最大深度 |
| `get_total_nodes()` | $O(n)$ | $O(h)$ | 遍歷所有節點 |
| `preorder_traversal()` | $O(n)$ | $O(h)$ | DFS 前序遍歷 |
| `inorder_traversal()` | $O(n)$ | $O(h)$ | DFS 中序遍歷 |
| `postorder_traversal()` | $O(n)$ | $O(h)$ | DFS 後序遍歷 |
| `level_order_traversal()` | $O(n)$ | $O(w)$ | BFS 層序遍歷 |
| `is_full/complete()` | $O(n)$ | $O(h)$ | 檢查所有節點性質 |

**說明**：$n$ = 節點數，$h$ = 樹高，$w$ = 樹寬度

---

## 程式檔案

1. **`tree_all_in_one.py`** - 完整實現，約 340 行代碼

可直接執行：

```bash
python tree_all_in_one.py
```

---

## 實測結果（範例輸出）

執行後的輸出示範如下：

```
【有根樹演示】
  節點：6 | 高：2 | 葉：['D', 'E', 'F']
  前序：['A', 'B', 'D', 'E', 'C', 'F']
  後序：['D', 'E', 'B', 'F', 'C', 'A']
  層序：['A', 'B', 'C', 'D', 'E', 'F']

【二元樹演示】
  節點：7 | 高：2 | 葉：[4, 5, 6, 7]
  滿樹：True | 完全：True
  前序：[1, 2, 4, 5, 3, 6, 7]
  中序：[4, 2, 5, 1, 6, 3, 7]
  後序：[4, 5, 2, 6, 7, 3, 1]
  層序：[1, 2, 3, 4, 5, 6, 7]

【不完全二元樹演示】
  節點：6 | 高：2 | 葉：[3, 7, 20]
  滿樹：False | 完全：False
  中序：[3, 5, 7, 10, 15, 20]

【二元搜尋樹 - 中序得排序】
  前序：[10, 5, 2, 7, 15, 12, 20]
  中序：[2, 5, 7, 10, 12, 15, 20] ← 已排序！
  層序：[10, 5, 15, 2, 7, 12, 20]

【基礎測試】
  ✓ 有根樹、二元樹、遍歷、樹類型 - 全部通過

✅ 全部完成！
```

**說明**：各項操作皆符合樹的定義與遍歷規則，驗證實作正確。

---

## 結論

此樹結構實作完整涵蓋有根樹與二元樹的所有基礎操作，包括節點管理、樹的信息查詢、四種遍歷方式與樹類型驗證。所有核心操作均經過理論分析與實測驗證，時間複雜度符合預期（核心遍歷與查詢均為線性時間 $O(n)$）。整體實現符合 Assignment 2 對「Rooted Tree、Binary Tree、Tree Traversal」的完整要求。
