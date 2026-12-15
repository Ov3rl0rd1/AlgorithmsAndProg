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
        if child is not None:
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

    def _minimum(self, node):
        while node.left is not None:
            node = node.left
        return node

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

    def delete(self, key):
        target = self.search(key)
        if target is None:
            return False

        # Если у узла два потомка, переносим ключ последователя и удаляем последователя
        if target.left is not None and target.right is not None:
            successor = self._minimum(target.right)
            target.key = successor.key
            target = successor

        child = target.left if target.left is not None else target.right
        parent = target.parent
        removed_color = target.color

        self._replace(target, child)

        if removed_color == BLACK:
            if self._color(child) == RED:
                child.color = BLACK
            elif parent is not None:
                self._fix_delete(child, parent)

        if self.root is not None:
            self.root.color = BLACK
        return True

    def _fix_delete(self, node, parent):
        while node is not self.root and self._color(node) == BLACK:
            if node is parent.left:
                sibling = parent.right

                # Случай 4: брат B красный -> поворот F вокруг B, перекраска F и B
                if self._color(sibling) == RED:
                    sibling.color = BLACK
                    parent.color = RED
                    self._rotate_left(parent)
                    sibling = parent.right

                # Случаи 1 и 5: брат B и оба его потомка черные
                if self._color(sibling.left) == BLACK and self._color(sibling.right) == BLACK:
                    sibling.color = RED
                    if self._color(parent) == RED:
                        # Случай 1: отец F красный -> перекраска F и B завершает балансировку
                        parent.color = BLACK
                        break
                    # Случай 5: все узлы комбинации черные -> подъем вверх
                    node = parent
                    parent = node.parent
                    continue

                # Случай 3: брат B черный, дальний потомок CR черный, ближний CL красный
                if self._color(sibling.right) == BLACK:
                    sibling.left.color = BLACK
                    sibling.color = RED
                    self._rotate_right(sibling)
                    sibling = parent.right

                # Случай 2: брат B черный, дальний потомок CR красный
                sibling.color = parent.color
                parent.color = BLACK
                sibling.right.color = BLACK
                self._rotate_left(parent)
                break
            else:
                sibling = parent.left

                # Случай 4 (симметричный)
                if self._color(sibling) == RED:
                    sibling.color = BLACK
                    parent.color = RED
                    self._rotate_right(parent)
                    sibling = parent.left

                # Случаи 1 и 5 (симметричные)
                if self._color(sibling.left) == BLACK and self._color(sibling.right) == BLACK:
                    sibling.color = RED
                    if self._color(parent) == RED:
                        parent.color = BLACK
                        break
                    node = parent
                    parent = node.parent
                    continue

                # Случай 3 (симметричный)
                if self._color(sibling.left) == BLACK:
                    sibling.right.color = BLACK
                    sibling.color = RED
                    self._rotate_left(sibling)
                    sibling = parent.left

                # Случай 2 (симметричный)
                sibling.color = parent.color
                parent.color = BLACK
                sibling.left.color = BLACK
                self._rotate_right(parent)
                break

        if node is not None:
            node.color = BLACK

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


if __name__ == '__main__':
    values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]
    removals = [47, 29, 28, 41, 19, 31]

    tree = RBTree()
    for value in values:
        tree.insert(value)

    print('Исходное КЧ-дерево:')
    tree.print_tree()
    print('Черная высота:', tree.black_height())
    print()

    print('Удаление:')
    for value in removals:
        tree.delete(value)
        print(f'После удаления {value}:')
        tree.print_tree()
        print('Черная высота:', tree.black_height())
        print()
