from datetime import datetime
from classes.Node import Node
from classes.LinkedList import LinkedList
from classes.Stack import Stack


class Posts(LinkedList):
    def __init__(self):
        super().__init__()
        self.history = Stack()

    def showPosts(self):
        if not self.head:
            print("O usuário ainda não fez nenhum post.")
            return
        current = self.head
        i = 1
        while current:
            print(f"{i}. {current.data['content']} | Postado em: {current.data['date']}")
            current = current.next
            i += 1

    def _getNode(self, idx):
        current = self.head
        i = 1
        while current:
            if i == idx:
                return current

            current = current.next
            i+=1
        return None

    def editPost(self, idx, newCont):
        node = self._getNode(idx)
        if not node:
            return False, "A publicação não foi encontrada."

        self.history.push({
            "action": "edit",
            "index": idx,
            "oldCont": node.data["content"],
            "oldDate": node.data["date"]
        })

        node.data["content"] = newCont
        node.data["date"] = str(datetime.now().strftime("%d/%m/%Y %H:%M"))
        return True, "A publicação foi editada!"

    def deletePost(self, idx):
        if not self.head:
            return False, "Nenhuma publicação para excluir."

        if idx == 1:
            self.history.push({
                "action": "delete",
                "index": idx,
                "post": {
                    "content": self.head.data["content"],
                    "date": self.head.data["date"]
                },
                "prev": None
            })
            self.head = self.head.next
            return True, "Publicação excluída com sucesso!"

        prev = self._getNode(idx - 1)
        if not prev or not prev.next:
            return False, "A publicação não foi encontrada."

        self.history.push({
            "action": "delete",
            "index": idx,
            "post": {
                "content": prev.next.data["content"],
                "date": prev.next.data["date"]
            },
            "prev": prev
        })

        prev.next = prev.next.next
        return True, "Publicação excluída com sucesso!"

    def undo(self):
        if self.history.isEmpty():
            return False, "Nenhuma ação para desfazer."

        last = self.history.pop()

        if last["action"] == "edit":
            node = self._getNode(last["index"])
            if not node:
                return False, "Post não encontrado para desfazer."
            node.data["content"] = last["oldCont"]
            node.data["date"] = last["oldDate"]
            return True, "Edição desfeita com sucesso!"

        if last["action"] == "delete":
            restored = Node({
                "content": last["post"]["content"],
                "date": last["post"]["date"]
            })
            if last["index"] == 1:
                restored.next = self.head
                self.head = restored
            else:
                prev = last["prev"]
                restored.next = prev.next
                prev.next = restored
            return True, "Exclusão desfeita com sucesso!"

        return False, "Ação desconhecida."
    
    def showHistory(self):
        if self.history.isEmpty():
            print("Nenhum histórico de alterações.")
            return
        current = self.history.top
        i = 1
        while current:
            action = current.data["action"]
            if action == "edit":
                print(f"{i}. [EDIÇÃO] Post {current.data['index']} | Conteúdo anterior: \"{current.data['oldCont']}\" | Em: {current.data['oldDate']}")
            elif action == "delete":
                print(f"{i}. [EXCLUSÃO] Post {current.data['index']} | Conteúdo: \"{current.data['post']['content']}\" | Em: {current.data['post']['date']}")
            current = current.next
            i += 1