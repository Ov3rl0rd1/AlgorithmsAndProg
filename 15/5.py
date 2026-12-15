import random
import time

from trees import AVLTree, BST, RBTree, bfs, dfs_inorder


def measure_traversals(tree_cls, values, repeats=200):
    tree = tree_cls()
    for value in values:
        tree.insert(value)

    start = time.perf_counter()
    for _ in range(repeats):
        bfs(tree.root)
    bfs_us = (time.perf_counter() - start) / repeats * 1e6

    start = time.perf_counter()
    for _ in range(repeats):
        dfs_inorder(tree.root)
    dfs_us = (time.perf_counter() - start) / repeats * 1e6

    return bfs_us, dfs_us


def main():
    sizes = [10, 100, 1000]
    trees = [
        ('BST (несбал.)', BST),
        ('АВЛ-дерево', AVLTree),
        ('КЧ-дерево', RBTree),
    ]

    print('Среднее время полного обхода дерева (в микросекундах, мкс):')
    print()

    for n in sizes:
        random.seed(42)
        values = random.sample(range(1, n * 10 + 1), n)

        print(f'=== Количество узлов N = {n} ===')
        print(f'{"Дерево":<16} | {"BFS (мкс)":>12} | {"DFS (мкс)":>12}')
        print('-' * 46)
        for name, cls in trees:
            bfs_us, dfs_us = measure_traversals(cls, values)
            print(f'{name:<16} | {bfs_us:>12.3f} | {dfs_us:>12.3f}')
        print()


if __name__ == '__main__':
    main()
