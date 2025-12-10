class TreeNode:
    """Узел бинарного дерева"""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None  # левый потомок
        self.right = None  # правый потомок
    def __str__(self):
        return self.value
class BinarySearchTree:
    def __init__(self):
        self.root = None
    def insert(self,key, value):
        if self.root is None:
            self.root = TreeNode(key, value)
            return  
        res = self.search(key)
        if res:
            res.value = value
        else: 
            parent = self.root
            while parent:
                if (key < parent.key):
                    res = parent
                    parent = parent.left
                elif (key > parent.key):
                    res = parent
                    parent = parent.right
            if (key < res.key):
                res.left = TreeNode(key, value)
            else: res.right = TreeNode(key, value)


    def search(self, key):
        count = self.root
        while count:
            if (count.key == key):
                break
            elif (key < count.key):
                count = count.left
            elif (key > count.key):
                count = count.right
        return count
    
    def delete(self,key):
        res = None
        parent = self.root

        while parent:
            if (key < parent.key):
                res = parent
                parent = parent.left
            elif (key > parent.key):
                res = parent
                parent = parent.right
            else:
                break   
        if parent == None:
            return None
        elif parent.left == None and parent.right == None:

            if res.right == parent:
                res.right = None
            else: res.left = None

        elif parent.left == None or parent.right == None:
            if res.right == parent:
                if parent.right is None:
                    res.right = parent.left
                else: res.right = parent.right
            else: 
                if parent.left is None:
                    res.left = parent.right
                else: res.left = parent.left

        else: 
            parent = parent.right
            while parent.left:
                parent = parent.left

            self.delete(parent.key)
            if (res.key < parent.key):
                res.right.key, res.right.value = parent.key, parent.value
            else: 
                res.left.key, res.left.value = parent.key, parent.value

    def height(self):
        def check (node):
            if node is None:
                return 0
            left_height = check(node.left)
            right_height = check(node.right)
            return 1 + max(left_height, right_height)
        return check(self.root)
    def is_balanced(self):
        def check_balance(node):
            if node is None:
                return True, 0
            left_balanced, left_height = check_balance(node.left)
            right_balanced, right_height = check_balance(node.right)
            current_balanced = abs(left_height - right_height) <= 1
            height = 1 + max(left_height, right_height)
            balanced = left_balanced and right_balanced and current_balanced
            return balanced, height
        
        balanced, _ = check_balance(self.root)
        return balanced