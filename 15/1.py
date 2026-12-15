class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = Node(key)
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = Node(key)
                    return
                current = current.right
            else:
                return

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.key)
        self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node is None:
            return
        result.append(node.key)
        self._preorder(node.left, result)
        self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node is None:
            return
        self._postorder(node.left, result)
        self._postorder(node.right, result)
        result.append(node.key)

    def reverse_inorder(self):
        result = []
        self._reverse_inorder(self.root, result)
        return result

    def _reverse_inorder(self, node, result):
        if node is None:
            return
        self._reverse_inorder(node.right, result)
        result.append(node.key)
        self._reverse_inorder(node.left, result)

    def reverse_preorder(self):
        result = []
        self._reverse_preorder(self.root, result)
        return result

    def _reverse_preorder(self, node, result):
        if node is None:
            return
        result.append(node.key)
        self._reverse_preorder(node.right, result)
        self._reverse_preorder(node.left, result)

    def reverse_postorder(self):
        result = []
        self._reverse_postorder(self.root, result)
        return result

    def _reverse_postorder(self, node, result):
        if node is None:
            return
        self._reverse_postorder(node.right, result)
        self._reverse_postorder(node.left, result)
        result.append(node.key)


if __name__ == '__main__':
    values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]
    bst = BST()
    for value in values:
        bst.insert(value)

    print('Рекурсивный обход в глубину (DFS):')
    print('In-order:          ', bst.inorder())
    print('Pre-order:         ', bst.preorder())
    print('Post-order:        ', bst.postorder())
    print('Reverse In-order:  ', bst.reverse_inorder())
    print('Reverse Pre-order: ', bst.reverse_preorder())
    print('Reverse Post-order:', bst.reverse_postorder())
