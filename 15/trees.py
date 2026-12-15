from collections import deque

RED = 'red'
BLACK = 'black'


class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return current
            current = current.left if key < current.key else current.right
        return None

    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
            return
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = BSTNode(key)
                    return
                current = current.left
            elif key > current.key:
                if current.right is None:
                    current.right = BSTNode(key)
                    return
                current = current.right
            else:
                return

    def delete(self, key):
        parent = None
        current = self.root
        while current is not None and current.key != key:
            parent = current
            current = current.left if key < current.key else current.right
        if current is None:
            return False

        if current.left is not None and current.right is not None:
            succ_parent = current
            succ = current.right
            while succ.left is not None:
                succ_parent = succ
                succ = succ.left
            current.key = succ.key
            parent, current = succ_parent, succ

        child = current.left if current.left is not None else current.right
        if parent is None:
            self.root = child
        elif parent.left is current:
            parent.left = child
        else:
            parent.right = child
        return True


class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def _height(self, node):
        return node.height if node is not None else 0

    def _balance_factor(self, node):
        return self._height(node.right) - self._height(node.left)

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _rotate_right(self, node):
        new_root = node.left
        node.left = new_root.right
        new_root.right = node
        self._update_height(node)
        self._update_height(new_root)
        return new_root

    def _rotate_left(self, node):
        new_root = node.right
        node.right = new_root.left
        new_root.left = node
        self._update_height(node)
        self._update_height(new_root)
        return new_root

    def _balance(self, node):
        self._update_height(node)
        balance = self._balance_factor(node)
        if balance > 1:
            if self._balance_factor(node.right) < 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        if balance < -1:
            if self._balance_factor(node.left) > 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        return node

    def search(self, key):
        current = self.root
        while current is not None:
            if key == current.key:
                return current
            current = current.left if key < current.key else current.right
        return None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return AVLNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node
        return self._balance(node)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right = self._delete(node.right, successor.key)
        return self._balance(node)


class RBNode:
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

        node = RBNode(key, parent)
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

        if target.left is not None and target.right is not None:
            successor = target.right
            while successor.left is not None:
                successor = successor.left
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
                if self._color(sibling) == RED:
                    sibling.color = BLACK
                    parent.color = RED
                    self._rotate_left(parent)
                    sibling = parent.right
                if self._color(sibling.left) == BLACK and self._color(sibling.right) == BLACK:
                    sibling.color = RED
                    if self._color(parent) == RED:
                        parent.color = BLACK
                        break
                    node = parent
                    parent = node.parent
                    continue
                if self._color(sibling.right) == BLACK:
                    sibling.left.color = BLACK
                    sibling.color = RED
                    self._rotate_right(sibling)
                    sibling = parent.right
                sibling.color = parent.color
                parent.color = BLACK
                sibling.right.color = BLACK
                self._rotate_left(parent)
                break
            else:
                sibling = parent.left
                if self._color(sibling) == RED:
                    sibling.color = BLACK
                    parent.color = RED
                    self._rotate_right(parent)
                    sibling = parent.left
                if self._color(sibling.left) == BLACK and self._color(sibling.right) == BLACK:
                    sibling.color = RED
                    if self._color(parent) == RED:
                        parent.color = BLACK
                        break
                    node = parent
                    parent = node.parent
                    continue
                if self._color(sibling.left) == BLACK:
                    sibling.right.color = BLACK
                    sibling.color = RED
                    self._rotate_left(sibling)
                    sibling = parent.left
                sibling.color = parent.color
                parent.color = BLACK
                sibling.left.color = BLACK
                self._rotate_right(parent)
                break

        if node is not None:
            node.color = BLACK


def dfs_inorder(root):
    result = []

    def _walk(node):
        if node is None:
            return
        _walk(node.left)
        result.append(node.key)
        _walk(node.right)

    _walk(root)
    return result


def bfs(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        result.append(node.key)
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return result
