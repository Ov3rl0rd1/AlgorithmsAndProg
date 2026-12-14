RED = 'red'
BLACK = 'black'


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.color = RED


class LLRBTree:
    def __init__(self):
        self.root = None

    def _is_red(self, node):
        return node is not None and node.color == RED

    def _rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        new_root.color = node.color
        node.color = RED
        return new_root

    def _rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        new_root.color = node.color
        node.color = RED
        return new_root

    def _flip_colors(self, node):
        node.color = RED
        node.left.color = BLACK
        node.right.color = BLACK

    def search(self, key):
        current = self.root
        while current is not None and current.key != key:
            current = current.left if key < current.key else current.right
        return current

    def insert(self, key):
        self.root = self._insert(self.root, key)
        self.root.color = BLACK

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        if self._is_red(node.right) and not self._is_red(node.left):
            node = self._rotate_left(node)
        if self._is_red(node.left) and not self._is_red(node.left.left): #
            node = self._rotate_right(node)
        if self._is_red(node.left) and self._is_red(node.right):
            self._flip_colors(node)
        return node

    def _print_tree(self, node, level=0, prefix='R: '):
        if node is not None:
            print(' ' * (level * 4) + prefix + f'{node.key} ({node.color})')
            self._print_tree(node.left, level + 1, 'L: ')
            self._print_tree(node.right, level + 1, 'R: ')

    def print_tree(self):
        if self.root is None:
            print('Дерево пустое')
        else:
            self._print_tree(self.root)


values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]

tree = LLRBTree()

print('Вставка:')
for value in values:
    tree.insert(value)
    print(f'После вставки {value}:')
    tree.print_tree()
    print()

print('Поиск 31:', tree.search(31).key if tree.search(31) else None)
print('Поиск 100:', tree.search(100).key if tree.search(100) else None)
