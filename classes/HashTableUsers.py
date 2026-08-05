from classes.LinkedList import LinkedList
from classes.User import User


class HashTableUsers:
    def __init__(self, initialSize=13):
        self.size = initialSize
        self.totalUsers = 0
        self.table = [LinkedList() for _ in range(self.size)]
        self.resizeFactor = 0.75

    def generateHash(self, username, finalSize):
        hash = 0
        for char in username:
            hash = (hash * 31 + ord(char)) % finalSize
        return hash

    def resize(self):
        self.size *= 2
        newTable = [LinkedList() for _ in range(self.size)]
        for linkedList in self.table:
            current = linkedList.head
            while current:
                user = current.data
                hash = self.generateHash(user.username, self.size)
                newTable[hash].add(user)
                current = current.next
        self.table = newTable

    def search(self, username):
        hash = self.generateHash(username, self.size)
        usersInHash = self.table[hash]
        current = usersInHash.head
        while current:
            if current.data.username == username:
                user = current.data
                return user
            current = current.next
        return None

    def signUp(self, username, password):
        if self.totalUsers / self.size >= self.resizeFactor:
            self.resize()
        if self.search(username):
            return False, "Nome de usuário indisponível."
        newUser = User(username, password)
        hash = self.generateHash(username, self.size)
        UsersInHash = self.table[hash]
        UsersInHash.add(newUser)
        self.totalUsers += 1

        return True, newUser

    def login(self, username, password):
        user = self.search(username)
        if not user:
            return False, "Usuário não encontrado."
        if user.password != password:
            return False, "Senha incorreta."
        return True, user

    def getAllUsers(self):
        users = LinkedList()
        for linked_list in self.table:
            current = linked_list.head
            while current:
                users.add(current.data)
                current = current.next
        return users