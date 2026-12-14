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

    def delete(self, key):
        self.root, _ = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None, False

        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
            return node, deleted
        if key > node.key:
            node.right, deleted = self._delete(node.right, key)
            return node, deleted

        if node.left is None and node.right is None:
            return None, True
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True

        successor = self._min(node.right)
        node.key = successor.key
        node.right, _ = self._delete(node.right, successor.key)
        return node, True

    def _min(self, node):
        while node.left is not None:
            node = node.left
        return node

    def _print_tree(self, node, level=0, prefix='R: '):
        if node is not None:
            print(' ' * (level * 4) + prefix + str(node.key))
            self._print_tree(node.left, level + 1, 'L: ')
            self._print_tree(node.right, level + 1, 'R: ')

    def print_tree(self):
        self._print_tree(self.root)


values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]
removals = [47, 29, 28]

bst = BST()
print('Вставка:')
for value in values:
    bst.insert(value)
    print(f'После вставки {value}:')
    bst.print_tree()
    print()

print('Удаление:')
for value in removals:
    bst.delete(value)
    print(f'После удаления {value}:')
    bst.print_tree()
    print()
