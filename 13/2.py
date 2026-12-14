RED = 'red'
BLACK = 'black'


class Node:
    def __init__(self, key, parent=None):
        self.key = key
        self.left = None
        self.right = None
        self.parent = parent
        self.color = RED


class RBTree:
    def __init__(self):
        self.root = None

    def _color(self, node):
        return node.color if node is not None else BLACK

    def _replace(self, node, child):
        child.parent = node.parent
        if node.parent is None:
            self.root = child
        elif node.parent.left is node:
            node.parent.left = child
        else:
            node.parent.right = child

    def _rotate_left(self, node):
        child = node.right
        node.right = child.left
        if child.left is not None:
            child.left.parent = node
        self._replace(node, child)
        child.left = node
        node.parent = child

    def _rotate_right(self, node):
        child = node.left
        node.left = child.right
        if child.right is not None:
            child.right.parent = node
        self._replace(node, child)
        child.right = node
        node.parent = child

    def search(self, key):
        current = self.root
        while current is not None and current.key != key:
            current = current.left if key < current.key else current.right
        return current

    def insert(self, key):
        parent = None
        current = self.root
        while current is not None:
            if key == current.key:
                return current
            parent = current
            current = current.left if key < current.key else current.right

        node = Node(key, parent)
        if parent is None:
            self.root = node
        elif key < parent.key:
            parent.left = node
        else:
            parent.right = node
        self._fix_insert(node)
        return node

    def _fix_insert(self, node):
        while self._color(node.parent) == RED:
            parent = node.parent
            grandparent = parent.parent
            uncle = grandparent.right if parent is grandparent.left else grandparent.left

            if self._color(uncle) == RED:
                parent.color = uncle.color = BLACK
                grandparent.color = RED
                node = grandparent
                continue

            if parent is grandparent.left:
                if node is parent.right:
                    self._rotate_left(parent)
                    node, parent = parent, node
                self._rotate_right(grandparent)
            else:
                if node is parent.left:
                    self._rotate_right(parent)
                    node, parent = parent, node
                self._rotate_left(grandparent)
            parent.color = BLACK
            grandparent.color = RED

        self.root.color = BLACK

    def black_height(self):
        height = 0
        node = self.root
        while node is not None:
            if node.color == BLACK:
                height += 1
            node = node.left
        return height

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

tree = RBTree()

print('Вставка:')
for value in values:
    tree.insert(value)
    print(f'После вставки {value}:')
    tree.print_tree()
    print()

print('Поиск 31:', tree.search(31).key if tree.search(31) else None)
print('Поиск 100:', tree.search(100).key if tree.search(100) else None)
print('Черная высота:', tree.black_height())
