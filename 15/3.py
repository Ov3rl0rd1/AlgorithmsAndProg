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

    def inorder_iter(self):
        result = []
        stack = []
        current = self.root
        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.key)
            current = current.right
        return result

    def preorder_iter(self):
        if self.root is None:
            return []
        result = []
        stack = [self.root]
        while stack:
            node = stack.pop()
            result.append(node.key)
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)
        return result

    def postorder_iter(self):
        if self.root is None:
            return []
        result = []
        stack = [self.root]
        while stack:
            node = stack.pop()
            result.append(node.key)
            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)
        result.reverse()
        return result

    def reverse_inorder_iter(self):
        result = []
        stack = []
        current = self.root
        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.right
            current = stack.pop()
            result.append(current.key)
            current = current.left
        return result

    def reverse_preorder_iter(self):
        if self.root is None:
            return []
        result = []
        stack = [self.root]
        while stack:
            node = stack.pop()
            result.append(node.key)
            if node.left is not None:
                stack.append(node.left)
            if node.right is not None:
                stack.append(node.right)
        return result

    def reverse_postorder_iter(self):
        if self.root is None:
            return []
        result = []
        stack = [self.root]
        while stack:
            node = stack.pop()
            result.append(node.key)
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)
        result.reverse()
        return result


if __name__ == '__main__':
    values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]
    bst = BST()
    for value in values:
        bst.insert(value)

    print('Итеративный обход в глубину (DFS):')
    print('In-order:          ', bst.inorder_iter())
    print('Pre-order:         ', bst.preorder_iter())
    print('Post-order:        ', bst.postorder_iter())
    print('Reverse In-order:  ', bst.reverse_inorder_iter())
    print('Reverse Pre-order: ', bst.reverse_preorder_iter())
    print('Reverse Post-order:', bst.reverse_postorder_iter())
