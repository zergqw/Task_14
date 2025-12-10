from bst import BinarySearchTree

if __name__ == "__main__":
    tree = BinarySearchTree()
    tree.insert(50, "root")
    tree.insert(30, "left")
    tree.insert(70, "right")
    tree.insert(20, "left-left")
    tree.insert(40, "left-right")
    tree.insert(60, "right-left")
    tree.insert(80, "right-right")

    print("Поиск 40:", tree.search(40))
    print("Высота:", tree.height())
    print("Сбалансировано ли дерево:", tree.is_balanced())
    tree.delete(30)
    print("Удаление и поиск:", tree.search(30))