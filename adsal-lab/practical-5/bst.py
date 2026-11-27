class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        node = Node(value)

        if self.root is None:
            self.root = node
            return

        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = node
                    return

                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = node
                    return

                current = current.right
            else:
                return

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

    def postorder(self, node):
        if node is None:
            return

        self.postorder(node.left)
        self.postorder(node.right)
        print(node.value, end=" ")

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

        print("Postorder:", end=" ")
        self.postorder(self.root)
        print()


def select_option():
    try:
        operation = input(
            "[1]:Insert\n[2]:Search\n[3]:Traverse\n[4]:Exit\nSelect operation:"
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
    tree = BinarySearchTree()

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
                print("Invalid value")
                continue

            if tree.search(key):
                print("Key found")
            else:
                print("Key not found")
        elif operation == 3:
            tree.traverse()
        elif operation == 4:
            break
        else:
            print("Invalid selection")


if __name__ == "__main__":
    main()
