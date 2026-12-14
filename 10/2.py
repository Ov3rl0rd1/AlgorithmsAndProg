class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.parent = None


class BST:
    def __init__(self):
        self.root = None

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return current
            if key < current.key:
                current = current.left
            else:
                current = current.right
        return None

    def minimum(self, node=None):
        current = self.root if node is None else node
        while current is not None and current.left is not None:
            current = current.left
        return current

    def maximum(self, node=None):
        current = self.root if node is None else node
        while current is not None and current.right is not None:
            current = current.right
        return current

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return self.root

        parent = None
        current = self.root
        while current is not None:
            parent = current
            if key < current.key:
                current = current.left
            elif key > current.key:
                current = current.right
            else:
                return current

        new_node = Node(key)
        new_node.parent = parent
        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node
        return new_node

    def successor(self, node):
        if node is None:
            return None
        if node.right is not None:
            return self.minimum(node.right)

        parent = node.parent
        while parent is not None and parent.right is node:
            node = parent
            parent = parent.parent
        return parent

    def delete(self, key):
        node = self.search(key)
        if node is None:
            return None

        if node.left is None and node.right is None:
            if node.parent is None:
                self.root = None
            elif node.parent.left is node:
                node.parent.left = None
            else:
                node.parent.right = None
            return node

        if node.left is None or node.right is None:
            child = node.left if node.left is not None else node.right
            if node.parent is None:
                self.root = child
                child.parent = None
            elif node.parent.left is node:
                node.parent.left = child
            else:
                node.parent.right = child
            child.parent = node.parent
            return node

        successor = self.successor(node)
        node.key = successor.key
        if successor.parent.left is successor:
            successor.parent.left = successor.right
        else:
            successor.parent.right = successor.right
        if successor.right is not None:
            successor.right.parent = successor.parent
        return node

    def display(self):
        if self.root is None:
            print('Дерево пустое')
            return

        stack = [(self.root, 0, 'R: ')]
        while stack:
            node, level, prefix = stack.pop()
            print(' ' * (level * 4) + prefix + str(node.key))
            if node.right is not None:
                stack.append((node.right, level + 1, 'R: '))
            if node.left is not None:
                stack.append((node.left, level + 1, 'L: '))



values = [41, 48, 31, 34, 24, 19, 29, 25, 28, 26, 30, 54, 47, 51]

bst = BST()
for value in values:
    bst.insert(value)

print('Дерево:')
bst.display()
print()
print('Поиск 31:', bst.search(31).key if bst.search(31) else None)
print('Минимум:', bst.minimum().key)
print('Максимум:', bst.maximum().key)
print('Потомок для 31:', bst.successor(bst.search(31)).key if bst.successor(bst.search(31)) else None)
print('Удаление 47')
bst.delete(47)
bst.display()
print('Удаление 29')
bst.delete(29)
bst.display()
print('Удаление 28')
bst.delete(28)
bst.display()
