from classes.LinkedList import LinkedList
from classes.Node import Node

class Graph:
    def __init__(self):  
        self.vertices = LinkedList()

    def _findVertex(self, username):
        current = self.vertices.head
        while current:
            if current.data["vertex"] == username:
                return current.data
            current = current.next
        return None

    def addVertex(self, username):
        if self._findVertex(username):
            return
        self.vertices.add({"vertex": username, "neighbors": LinkedList()})

    def addEdge(self, username1, username2):
        v1 = self._findVertex(username1)
        v2 = self._findVertex(username2)
        if not v1 or not v2:
            return False

        current = v1["neighbors"].head
        while current:
            if current.data == username2:
                return False
            current = current.next
        v1["neighbors"].add(username2)
        v2["neighbors"].add(username1)
        return True

    def getNeighbors(self, username):
        vertex = self._findVertex(username)
        if not vertex:
            return LinkedList()
        return vertex["neighbors"]

    def bfs(self, start):
        visited = LinkedList()
        queue = LinkedList()
        result = LinkedList()

        visited.add(start)
        queue.add(start)

        while queue.head:
            current = queue.head.data
            queue.head = queue.head.next
            result.add(current)

            neighbors = self.getNeighbors(current)
            currentNeighbor = neighbors.head
            while currentNeighbor:
                if not self._isVisited(visited, currentNeighbor.data):
                    visited.add(currentNeighbor.data)
                    queue.add(currentNeighbor.data)
                currentNeighbor = currentNeighbor.next

        return result

    def shortestPath(self, start, end):
        if start == end:
            path = LinkedList()
            path.add(start)
            return path

        visited = LinkedList()
        queue = LinkedList()

        visited.add(start)
        startPath = LinkedList()
        startPath.add(start)
        queue.add({"node": start, "path": startPath})

        while queue.head:
            entry, queue = self._queueDequeue(queue)
            current = entry["node"]
            path = entry["path"]

            neighbors = self.getNeighbors(current)
            currentNeighbor = neighbors.head
            while currentNeighbor:
                neighbor = currentNeighbor.data
                if not self._isVisited(visited, neighbor):
                    newPath = LinkedList()
                    temp = path.head
                    while temp:
                        newPath.add(temp.data)
                        temp = temp.next
                    newPath.add(neighbor)
                    if neighbor == end:
                        return newPath
                    visited.add(neighbor)
                    queue.add({"node": neighbor, "path": newPath})
                currentNeighbor = currentNeighbor.next

        return None

    def suggestConnections(self, username):
        myFriends = self.getNeighbors(username)
        suggestions = LinkedList()

        friendNode = myFriends.head
        while friendNode:
            friend = friendNode.data
            friendOfFriends = self.getNeighbors(friend)
            fofNode = friendOfFriends.head
            while fofNode:
                fof = fofNode.data
                if fof == username:
                    fofNode = fofNode.next
                    continue
                if self._isVisited(myFriends, fof):
                    fofNode = fofNode.next
                    continue
                existing = self._findSuggestion(suggestions, fof)
                if existing:
                    existing["count"] += 1
                else:
                    suggestions.add({"user": fof, "count": 1})
                fofNode = fofNode.next
            friendNode = friendNode.next

        self._sortSuggestions(suggestions)
        return suggestions

    def _findSuggestion(self, suggestions, username):
        current = suggestions.head
        while current:
            if current.data["user"] == username:
                return current.data
            current = current.next
        return None

    def _sortSuggestions(self, suggestions):
        if not suggestions.head:
            return
        swapped = True
        while swapped:
            swapped = False
            current = suggestions.head
            while current.next:
                if current.data["count"] < current.next.data["count"]:
                    current.data, current.next.data = current.next.data, current.data
                    swapped = True
                current = current.next

    def _isVisited(self, visited, username):
        current = visited.head
        while current:
            if current.data == username:
                return True
            current = current.next
        return False

    def _queueDequeue(self, queue):
        data = queue.head.data
        queue.head = queue.head.next
        return data, queue