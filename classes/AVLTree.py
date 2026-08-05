from classes.LinkedList import LinkedList


class AVLNode:
    def __init__(self, username, popularity):
        self.username = username
        self.popularity = popularity
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def _height(self, node):
        if not node:
            return 0
        return node.height

    def _updateHeight(self, node):
        left = self._height(node.left)
        right = self._height(node.right)
        if left > right:
            node.height = 1 + left
        else:
            node.height = 1 + right

    def _balanceFactor(self, node):
        if not node:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _rotateRight(self, y):
        x = y.left
        t = x.right
        x.right = y
        y.left = t
        self._updateHeight(y)
        self._updateHeight(x)
        return x

    def _rotateLeft(self, x):
        y = x.right
        t = y.left
        y.left = x
        x.right = t
        self._updateHeight(x)
        self._updateHeight(y)
        return y

    def _balance(self, node):
        self._updateHeight(node)
        bf = self._balanceFactor(node)

        if bf > 1 and self._balanceFactor(node.left) >= 0:
            return self._rotateRight(node)
        if bf > 1 and self._balanceFactor(node.left) < 0:
            node.left = self._rotateLeft(node.left)
            return self._rotateRight(node)
        if bf < -1 and self._balanceFactor(node.right) <= 0:
            return self._rotateLeft(node)
        if bf < -1 and self._balanceFactor(node.right) > 0:
            node.right = self._rotateRight(node.right)
            return self._rotateLeft(node)

        return node

    def insert(self, username, popularity):
        self.root = self._insert(self.root, username, popularity)

    def _insert(self, node, username, popularity):
        if not node:
            return AVLNode(username, popularity)

        if popularity < node.popularity:
            node.left = self._insert(node.left, username, popularity)

        elif popularity > node.popularity:
            node.right = self._insert(node.right, username, popularity)

        else:
            if username < node.username:
                node.left = self._insert(node.left, username, popularity)

            elif username > node.username:
                node.right = self._insert(node.right, username, popularity)

            else:
                node.popularity = popularity
                return node

        return self._balance(node)

    def delete(self, username, popularity):
        self.root = self._delete(self.root, username, popularity)

    def _delete(self, node, username, popularity):
        if not node:
            return None

        if popularity < node.popularity:
            node.left = self._delete(node.left, username, popularity)

        elif popularity > node.popularity:
            node.right = self._delete(node.right, username, popularity)

        else:
            if username != node.username:
                if username < node.username:
                    node.left = self._delete(node.left, username, popularity)

                else:
                    node.right = self._delete(node.right, username, popularity)

            else:
                if not node.left:
                    return node.right

                if not node.right:
                    return node.left

                successor = self._minNode(node.right)

                node.username = successor.username
                node.popularity = successor.popularity
                node.right = self._delete(node.right, successor.username, successor.popularity)

        return self._balance(node)

    def _minNode(self, node):
        while node.left:
            node = node.left
        return node

    def search(self, username):
        return self._search(self.root, username)

    def _search(self, node, username):
        if not node:
            return None
        if node.username == username:
            return node
        left = self._search(node.left, username)
        if left:
            return left
        return self._search(node.right, username)

    def listOrdered(self):
        result = LinkedList()
        self._inOrderDesc(self.root, result)
        return result

    def _inOrderDesc(self, node, result):
        if not node:
            return
        self._inOrderDesc(node.right, result)
        result.add({"username": node.username, "popularity": node.popularity})
        self._inOrderDesc(node.left, result)

    def topUsers(self, n=5):
        result = LinkedList()
        self._collectTop(self.root, result, n)
        return result

    def _collectTop(self, node, result, n):
        if not node or self._countNodes(result) >= n:
            return
        self._collectTop(node.right, result, n)
        if self._countNodes(result) < n:
            result.add({"username": node.username, "popularity": node.popularity})
        self._collectTop(node.left, result, n)

    def _countNodes(self, linkedList):
        count = 0
        current = linkedList.head
        while current:
            count += 1
            current = current.next
        return count

    def updatePopularity(self, username, oldPopularity, newPopularity):
        self.delete(username, oldPopularity)
        self.insert(username, newPopularity)