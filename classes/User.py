from classes.Posts import Posts
from classes.Friends import Friends
from classes.FeedHeap import FeedHeap
from datetime import datetime
from classes.LinkedList import LinkedList

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.profile = {"bio": "", "instituicao": ""}
        self.posts = Posts()
        self.friends = Friends()
        self.interests = LinkedList()

    def editProfile(self, bio, instituicao):
        self.profile["bio"] = bio
        self.profile["instituicao"] = instituicao
        print(f"\nPerfil de {self.username} atualizado!")

    def post(self, content):
        newPost = {
            "content": content, 
            "date": str(datetime.now().strftime("%d/%m/%Y %H:%M"))
        }
        self.posts.add(newPost)

    def showProfile(self):
        print(f"Bio: {self.profile['bio'] or 'Nenhuma bio cadastrada.'}")
        print(f"Instituição: {self.profile['instituicao'] or 'Nenhuma instituição cadastrada.'}")
        
        if self.interests.head:
            print("Interesses: ", end="")
            current = self.interests.head

            while current:
                label = FeedHeap.interest_label(current.data)
                
                if current.next:
                    print(label, end=", ")
                else:
                    print(label)
                current = current.next

        else:
            print("Interesses: nenhum selecionado")
        print("\nPublicações")
        self.posts.showPosts()