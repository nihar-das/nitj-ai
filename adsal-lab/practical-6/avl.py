class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return 0

        return node.height

    def get_balance(self, node):
        if node is None:
            return 0

        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_left(self, node):
        right = node.right
        node.right = right.left
        right.left = node

        node.height = 1 + max(
            self.get_height(node.left), self.get_height(node.right)
        )
        right.height = 1 + max(
            self.get_height(right.left), self.get_height(right.right)
        )

        return right

    def rotate_right(self, node):
        left = node.left
        node.left = left.right
        left.right = node

        node.height = 1 + max(
            self.get_height(node.left), self.get_height(node.right)
        )
        left.height = 1 + max(
            self.get_height(left.left), self.get_height(left.right)
        )

        return left

    def rebalance(self, node):
        node.height = 1 + max(
            self.get_height(node.left), self.get_height(node.right)
        )
        balance = self.get_balance(node)

        if balance > 1:
            if self.get_balance(node.left) < 0:
                node.left = self.rotate_left(node.left)

            return self.rotate_right(node)
        elif balance < -1:
            if self.get_balance(node.right) > 0:
                node.right = self.rotate_right(node.right)

            return self.rotate_left(node)

        return node

    def insert_node(self, node, value):
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self.insert_node(node.left, value)
        elif value > node.value:
            node.right = self.insert_node(node.right, value)
        else:
            return node

        return self.rebalance(node)

    def insert(self, value):
        self.root = self.insert_node(self.root, value)

    def delete_node(self, node, key):
        if node is None:
            return None

        if key < node.value:
            node.left = self.delete_node(node.left, key)
        elif key > node.value:
            node.right = self.delete_node(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left

            successor = node.right
            while successor.left is not None:
                successor = successor.left

            node.value = successor.value
            node.right = self.delete_node(node.right, successor.value)

        return self.rebalance(node)

    def delete(self, key):
        if self.root is None:
            print("Tree empty")
            return

        if not self.search(key):
            print("Key not found")
            return

        self.root = self.delete_node(self.root, key)
        return key

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.value:
                return True
            elif key < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self, node):
        if node is None:
            return

        self.inorder(node.left)
        print(node.value, end=" ")
        self.inorder(node.right)

    def preorder(self, node):
        if node is None:
            return

        print(node.value, end=" ")
        self.preorder(node.left)
        self.preorder(node.right)

    def traverse(self):
        if self.root is None:
            print("Tree empty")
            return

        print("Inorder:", end=" ")
        self.inorder(self.root)
        print()

        print("Preorder:", end=" ")
        self.preorder(self.root)
        print()


def select_option():
    try:
        operation = input(
            "[1]:Insert\n[2]:Delete\n[3]:Search\n[4]:Traverse\n[5]:Exit\nSelect operation:"
        ).strip()

        if not operation:
            return None
        operation = int(operation)

    except ValueError:
        return None

    return operation


def take_value(prompt="Enter value:"):
    try:
        value = input(prompt).strip()

        if not value:
            return None
        value = int(value)

    except ValueError:
        return None

    return value


def main():
    tree = AVLTree()

    while True:
        # operation selection
        operation = select_option()

        # tree operations
        if operation == 1:
            value = take_value()

            if value is None:
                print("Invalid value")
                continue

            tree.insert(value)
        elif operation == 2:
            key = take_value("Enter key:")

            if key is None:
                print("Invalid key")
                continue

            value = tree.delete(key)
            if value is not None:
                print(value)
        elif operation == 3:
            key = take_value("Enter key:")

            if key is None:
                print("Invalid key")
                continue

            if tree.search(key):
                print("Key found")
            else:
                print("Key not found")
        elif operation == 4:
            tree.traverse()
        elif operation == 5:
            break
        else:
            print("Invalid selection")


if __name__ == "__main__":
    main()
