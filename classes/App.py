from CmdLine import CmdLine
from classes.HashTableUsers import HashTableUsers
from classes.Graph import Graph
from classes.FeedHeap import FeedHeap
from classes.LinkedList import LinkedList
from classes.AVLTree import AVLTree

clear = CmdLine().clear
section = CmdLine().section
option = CmdLine().option
error = CmdLine().error
success = CmdLine().success
wait = CmdLine().wait
write = CmdLine().write

class App:
    def __init__(self):
        self.hashTableUsers = HashTableUsers()
        self.currentSession = None
        self.graph = Graph()
        self.avl = AVLTree()

    def start(self):
        while True:
            clear()
            section("StudyConnect")
            option("1", "Fazer login")
            option("2", "Criar conta")
            option("0", "Sair")
            chosen = write("\nEscolha")

            if chosen == "1": self._loginScreen()
            elif chosen == "2": self._signUpScreen()
            elif chosen == "0": break

    def _loginScreen(self):
        clear()
        section("Login")
        username = write("Usuário")
        password = write("Senha")
        isOk, result = self.hashTableUsers.login(username, password)
        if isOk:
            self.currentSession = result
            success(f"Olá, @{self.currentSession.username}!")
            wait()
            self._mainMenu()
        else:
            error(result)
            wait()

    def _signUpScreen(self):
        clear()
        section("Criar conta")
        username = write("Usuário")
        password = write("Senha")
        isOk, result = self.hashTableUsers.signUp(username, password)
        if isOk:
            self.currentSession = result
            self.graph.addVertex(username)
            self.avl.insert(username, 0)
            success(f"Usuário {username} cadastrado com sucesso!")
            wait()
            self._selectInterests()
            self._mainMenu()
        else:
            error(result)
            wait()

    def _selectInterests(self):
        interests = FeedHeap.INTERESTS
        while True:
            clear()
            section("Selecione seus interesses")
            print(" Escolha os temas que mais te interessam.")
            print(" Digite os números separados por vírgula (ex: 1,3,5)\n")

            i = 1
            for key in interests:
                label  = FeedHeap.interest_label(key)
                marker = "[x]" if self._hasInterest(key) else "[ ]"
                print(f"  {marker} {i:2}. {label}")
                i += 1

            print("\n  [S] Salvar e continuar")
            print("  [L] Limpar seleção")

            choice = write("\nEscolha").strip().upper()

            if choice == "S":
                if not self.currentSession.interests.head:
                    error("Selecione ao menos um interesse antes de continuar.")
                    wait()
                else:
                    success("Interesses salvos!")
                    wait()
                    return

            elif choice == "L":
                self.currentSession.interests = LinkedList()

            else:
                self._processInterestInput(choice, interests)

    def _hasInterest(self, key):
        current = self.currentSession.interests.head

        while current:
            if current.data == key:
                return True

            current = current.next

        return False

    def _removeInterest(self, key):
        interests = self.currentSession.interests

        if not interests.head:
            return

        if interests.head.data == key:
            interests.head = interests.head.next
            return

        current = interests.head

        while current.next:
            if current.next.data == key:
                current.next = current.next.next
                return

            current = current.next

    def _processInterestInput(self, choice, interests):
        i = 0
        changed = False
        while i <= len(choice):
            num_str = ""
            while i < len(choice) and choice[i] != ",":
                if choice[i] != " ":
                    num_str += choice[i]
                i += 1
            i += 1

            if num_str.isdigit():
                n = int(num_str)
                if 1 <= n <= len(interests):
                    key = interests[n - 1]
                    if self._hasInterest(key):
                        self._removeInterest(key)
                    else:
                        self.currentSession.interests.add(key)
                    changed = True

        if not changed:
            error("Entrada inválida. Use números separados por vírgula.")
            wait()

    def _mainMenu(self):
        while True:
            clear()
            section(f"Menu - @{self.currentSession.username}")
            option("1", "Ver feed personalizado")
            option("2", "Criar post")
            option("3", "Ver meu perfil")
            option("4", "Editar perfil")
            option("5", "Meus interesses")
            option("6", "Gerenciar publicações")
            option("7", "Rede de amizades")
            option("8", "Índice de usuários")
            option("0", "Sair da conta")
            chosen = write("\nEscolha")

            if chosen == "1":   self._showFeed()
            elif chosen == "2": self._post()
            elif chosen == "3": self._profileScreen(self.currentSession.username)
            elif chosen == "4": self._editProfile()
            elif chosen == "5": self._selectInterests()
            elif chosen == "6": self._managePosts()
            elif chosen == "7": self._friendsMenu()
            elif chosen == "8": self._avlMenu()
            elif chosen == "0": self.currentSession = None; return

    def _showFeed(self):
        clear()
        section(f"Feed personalizado - @{self.currentSession.username}")

        if not self.currentSession.interests.head:
            print("\n Você ainda não selecionou interesses.")
            print(" Acesse 'Meus interesses' para personalizar seu feed.\n")
            wait()
            return

        feed_heap = FeedHeap()
        all_users = self.hashTableUsers.getAllUsers()
        total_posts = 0

        current_user = all_users.head
        while current_user:
            user = current_user.data
            current_node = user.posts.head
            while current_node:
                post = current_node.data
                score, featured = FeedHeap.calculate_score(
                    post["content"], self.currentSession.interests
                )
                if user.username == self.currentSession.username:
                    score += 1
                feed_heap.insert(post, user.username, score, featured)
                total_posts += 1
                current_node = current_node.next
            current_user = current_user.next

        if feed_heap.is_empty():
            print("\n Nenhum post encontrado na rede ainda.\n")
            wait()
            return

        print(f"\n Total de posts na rede: {total_posts}")
        print()

        sorted_feed = feed_heap.get_sorted_feed()
        rank = 1
        current = sorted_feed.head
        while current:
            entry    = current.data
            post     = entry["post"]
            author   = entry["author"]
            score    = entry["score"]
            featured = entry["featured"]

            star     = "★ " if featured else "  "
            destaque = " [DESTAQUE]" if featured else ""

            print(f" {star}#{rank:02d} | @{author}{destaque}")
            print(f"       {post['content']}")
            print(f"       Relevância: {score} pts | {post['date']}")
            print()

            rank += 1
            current = current.next

        wait()

    def _post(self):
        text = write("O que deseja publicar?")
        if text:
            self.currentSession.post(text)
            success("Post publicado!")
        wait()

    def _profileScreen(self, username):
        user = self.hashTableUsers.search(username)
        if not user: return
        clear()
        section(f"Perfil: @{user.username}")
        user.showProfile()
        wait()

    def _editProfile(self):
        clear()
        section(f"Editar perfil: @{self.currentSession.username}")
        bio = write("Bio")
        instituicao = write("Instituição")
        self.currentSession.editProfile(bio, instituicao)
        wait()

    def _managePosts(self):

        while True:
            clear()
            section(f"Gerenciar publicações - @{self.currentSession.username}")
            option("1", "Editar publicação")
            option("2", "Excluir publicação")
            option("3", "Desfazer última edição")
            option("4", "Exibir histório de edições")
            option("0", "Voltar")
            choice = write("\nEscolha uma opção")

            if choice == "1": self._editPost()
            elif choice == "2": self._deletePost()
            elif choice == "3": self._undoPost()
            elif choice == "4": self._showPostHistory()
            elif choice == "0": return
            else:
                return "Opção inválida"

    def _editPost(self):
        clear()

        section("Editar Postagem")
        self.currentSession.posts.showPosts()

        if not self.currentSession.posts.head:
            wait()
            return

        idx = write("\nNúmero da postagem para editar")

        if not idx.isdigit():
            error("Número inserido inválido!")
            wait()
            return

        newCont = write("Nova publicação")
        isOk, result = self.currentSession.posts.editPost(int(idx), newCont)

        if isOk:
            success(result)
        else:
            error(result)
        wait()

    def _deletePost(self):
        clear()
        section("Excluir Post")
        self.currentSession.posts.showPosts()
        if not self.currentSession.posts.head:
            wait()
            return
        index = write("\nNúmero do post a excluir")
        if not index.isdigit():
            error("Número inválido.")
            wait()
            return
        isOk, result = self.currentSession.posts.deletePost(int(index))
        if isOk: success(result)
        else: error(result)
        wait()

    def _undoPost(self):
        clear()
        section("Desfazer Última Ação")
        isOk, result = self.currentSession.posts.undo()
        if isOk: success(result)
        else: error(result)
        wait()

    def _showPostHistory(self):
        clear()
        section("Histórico de Alterações")
        self.currentSession.posts.showHistory()
        wait()

    def _friendsMenu(self):
        while True:
            clear()
            section(f"Rede de Amizades - @{self.currentSession.username}")
            option("1", "Adicionar amigo")
            option("2", "Ver meus amigos")
            option("3", "Sugestões de usuários")
            option("4", "Explorar rede")
            option("0", "Voltar")
            chosen = write("\nEscolha")

            if chosen == "1": self._addFriend()
            elif chosen == "2": self._showFriends()
            elif chosen == "3": self._suggestConnections()
            elif chosen == "4": self._bfsExplore()
            elif chosen == "0": return

    def _addFriend(self):
        clear()
        section("Adicionar Amigo")
        username = write("Usuário a adicionar")
        if username == self.currentSession.username:
            error("Você não pode adicionar a si mesmo.")
            wait()
            return
        if not self.hashTableUsers.search(username):
            error("Usuário não encontrado.")
            wait()
            return

        self.graph.addVertex(username)

        oldPop1 = self._countFriends(self.currentSession.username)
        oldPop2 = self._countFriends(username)

        added = self.graph.addEdge(self.currentSession.username, username)
        if added:
            self.avl.updatePopularity(self.currentSession.username, oldPop1, oldPop1 + 1)
            self.avl.updatePopularity(username, oldPop2, oldPop2 + 1)
            success(f"@{username} adicionado como amigo!")
        else:
            error("Vocês já são amigos.")
        wait()

    def _countFriends(self, username):
        friends = self.graph.getNeighbors(username)
        count = 0
        current = friends.head
        while current:
            count += 1
            current = current.next
        return count

    def _showFriends(self):
        clear()
        section(f"Amigos de @{self.currentSession.username}")
        friends = self.graph.getNeighbors(self.currentSession.username)
        if not friends:
            print("Você ainda não tem amigos adicionados.")
        i = 1
        current = friends.head
        while current:
            print(f"{i}. @{current.data}")
            current = current.next
            i += 1
        wait()

    def _suggestConnections(self):
        clear()
        section("Sugestões de Conexão")
        suggestions = self.graph.suggestConnections(self.currentSession.username)
        if not suggestions:
            print("Nenhuma sugestão disponível no momento.")
        i = 1
        current = suggestions.head
        while current:
            print(f"{i}. @{current.data['user']} — {current.data['count']} amigo(s) em comum")
            current = current.next
            i += 1
        wait()

    def _bfsExplore(self):
        clear()
        section("Explorar rede")
        result = self.graph.bfs(self.currentSession.username)
        print("Usuários encontrados na rede:")
        i = 1
        current = result.head
        while current:
            print(f"{i}. @{current.data}")
            current = current.next
            i += 1
        wait()

    def _avlMenu(self):
        while True:
            clear()
            section("Índice de usuários")
            option("1", "Buscar usuário")
            option("2", "Listar todos por popularidade")
            option("3", "Top 5 usuários")
            option("0", "Voltar")
            chosen = write("\nEscolha")

            if chosen == "1":   self._avlSearch()
            elif chosen == "2": self._avlListAll()
            elif chosen == "3": self._avlTop5()
            elif chosen == "0": return

    def _avlSearch(self):
        clear()
        section("Buscar usuário")
        username = write("Nome do usuário")
        node = self.avl.search(username)
        if not node:
            error("Usuário não encontrado no índice.")
        else:
            print(f"\n @{node.username}")
            print(f"  Popularidade: {node.popularity} amigo(s)")
        wait()

    def _avlListAll(self):
        clear()
        section("Todos os usuários por popularidade")
        result = self.avl.listOrdered()

        if not result.head:
            print("Nenhum usuário cadastrado.")

        i = 1
        current = result.head

        while current:
            print(f"{i}. @{current.data['username']} — {current.data['popularity']} amigo(s)")
            current = current.next
            i += 1

        wait()

    def _avlTop5(self):
        clear()
        section("Top 5 usuários")

        top = self.avl.topUsers(5)
        if not top.head:
            print("Nenhum usuário cadastrado.")

        i = 1
        current = top.head
        while current:
            print(f"{i}. @{current.data['username']} — {current.data['popularity']} amigo(s)")
            current = current.next
            i += 1

        wait()