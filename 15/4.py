import random
import time

from trees import AVLTree, BST, RBTree


def measure_operations(tree_cls, values, test_keys, repeats=500):
    tree = tree_cls()
    for value in values:
        tree.insert(value)

    # Поиск существующих элементов
    start = time.perf_counter()
    for _ in range(repeats):
        for key in test_keys:
            tree.search(key)
    search_us = (time.perf_counter() - start) / (repeats * len(test_keys)) * 1e6

    # Добавление и удаление нового элемента (размер дерева остается равным N)
    new_key = max(values) + 1
    insert_total = 0.0
    delete_total = 0.0
    for _ in range(repeats):
        t0 = time.perf_counter()
        tree.insert(new_key)
        t1 = time.perf_counter()
        tree.delete(new_key)
        t2 = time.perf_counter()
        insert_total += t1 - t0
        delete_total += t2 - t1

    insert_us = insert_total / repeats * 1e6
    delete_us = delete_total / repeats * 1e6
    return search_us, insert_us, delete_us


def main():
    sizes = [10, 100, 1000]
    trees = [
        ('BST (несбал.)', BST),
        ('АВЛ-дерево', AVLTree),
        ('КЧ-дерево', RBTree),
    ]

    print('Среднее время одной операции (в микросекундах, мкс):')
    print()

    for n in sizes:
        random.seed(42)
        values = random.sample(range(1, n * 10 + 1), n)
        test_keys = random.sample(values, min(10, n))

        print(f'=== Количество узлов N = {n} ===')
        print(f'{"Дерево":<16} | {"Поиск (мкс)":>12} | {"Вставка (мкс)":>14} | {"Удаление (мкс)":>15}')
        print('-' * 66)
        for name, cls in trees:
            search_us, insert_us, delete_us = measure_operations(cls, values, test_keys)
            print(f'{name:<16} | {search_us:>12.3f} | {insert_us:>14.3f} | {delete_us:>15.3f}')
        print()


if __name__ == '__main__':
    main()
