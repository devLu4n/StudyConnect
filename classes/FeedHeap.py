from classes.Node import Node

class HeapArray:
    def __init__(self):
        self.head = None
        self.size = 0

    def appendEnd(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            self.size += 1
            return
        
        current = self.head

        while current.next:
            current = current.next

        current.next = node
        self.size += 1

    def get(self, i):
        current = self.head
        idx = 0

        while current:
            if idx == i:
                return current.data

            current = current.next
            idx += 1

        return None

    def set(self, i, data):
        current = self.head
        idx = 0

        while current:
            if idx == i:
                current.data = data
                return

            current = current.next
            idx += 1

    def pop_last(self):
        if not self.head:
            return None

        if not self.head.next:
            data = self.head.data
            self.head = None
            self.size -= 1
            return data

        current = self.head

        while current.next.next:
            current = current.next

        data = current.next.data
        current.next = None
        self.size -= 1
        return data

    def is_empty(self):
        return self.size == 0

    def copy(self):
        new = HeapArray()
        current = self.head

        while current:
            new.appendEnd(current.data)
            current = current.next
        return new

class FeedHeap:
    INTERESTS = [
        "viagens",
        "localização",
        "eventos",
        "calendario academico",
        "avaliacoes",
        "esportes",
        "monitoria",
        "projetos",
        "disciplinas",
    ]

    KEYWORDS = {
        "viagens":              ["viagem", "viagens", "trip", "viajar", "destino", "passagem", "mochilão"],
        "localização":          ["localização", "lugar", "onde", "mapa", "campus", "sala", "bloco", "endereço"],
        "eventos":              ["evento", "eventos", "festa", "show", "palestra", "workshop", "seminário", "hackathon"],
        "calendario academico": ["calendário", "prazo", "data", "deadline", "semestre", "matrícula", "colação", "formatura"],
        "avaliacoes":           ["avaliação", "prova", "nota", "av1", "av2", "exame", "teste", "gabarito"],
        "esportes":             ["esporte", "futebol", "basquete", "treino", "academia", "corrida", "jogo", "partida"],
        "monitoria":            ["monitoria", "monitor", "dúvida", "plantão", "tutoria", "reforço", "ajuda acadêmica"],
        "projetos":             ["projeto", "projetos", "tcc", "trabalho", "grupo", "equipe", "desenvolvimento"],
        "disciplinas":          ["disciplina", "aula", "matéria", "turma", "professor", "código", "grade", "ementa"],
    }

    def __init__(self):
        self._heap = HeapArray()

    def _parent(self, i):
        return (i - 1) // 2

    def _left(self, i):
        return 2 * i + 1

    def _right(self, i):
        return 2 * i + 2

    def _swap(self, i, j):
        a = self._heap.get(i)
        b = self._heap.get(j)
        self._heap.set(i, b)
        self._heap.set(j, a)

    def _heapify_up(self, i):
        while i > 0:
            p = self._parent(i)
            if self._heap.get(i)["score"] > self._heap.get(p)["score"]:
                self._swap(i, p)
                i = p
            else:
                break

    def _heapify_down(self, i):
        size = self._heap.size
        while True:
            largest = i
            l = self._left(i)
            r = self._right(i)
            if l < size and self._heap.get(l)["score"] > self._heap.get(largest)["score"]:
                largest = l
            if r < size and self._heap.get(r)["score"] > self._heap.get(largest)["score"]:
                largest = r
            if largest != i:
                self._swap(i, largest)
                i = largest
            else:
                break

    def insert(self, post_data, author, score, featured=False):
        entry = {
            "post":     post_data,
            "author":   author,
            "score":    score,
            "featured": featured,
        }
        self._heap.appendEnd(entry)
        self._heapify_up(self._heap.size - 1)

    def extract_max(self):
        if self._heap.is_empty():
            return None
        if self._heap.size == 1:
            return self._heap.pop_last()
        max_entry = self._heap.get(0)
        self._heap.set(0, self._heap.pop_last())
        self._heapify_down(0)
        return max_entry

    def peek(self):
        return self._heap.get(0) if not self._heap.is_empty() else None

    def size(self):
        return self._heap.size

    def is_empty(self):
        return self._heap.is_empty()

    def _build_heap(self):
        n = self._heap.size
        i = n // 2 - 1
        while i >= 0:
            self._heapify_down(i)
            i -= 1

    def get_sorted_feed(self):
        temp = FeedHeap()
        temp._heap = self._heap.copy()
        result = LinkedResult()
        while not temp.is_empty():
            result.add(temp.extract_max())
        return result

    @staticmethod
    def calculate_score(content, user_interests):
        content_lower = content.lower()
        score = 0
        matched = 0
        current = user_interests.head
        while current:
            interest = current.data
            keywords = FeedHeap.KEYWORDS.get(interest, [interest])
            for kw in keywords:
                if kw in content_lower:
                    score += 3
                    matched += 1
                    break
            current = current.next
        if matched > 0:
            score += 1
        featured = score >= 6
        return score, featured

    @staticmethod
    def interest_label(key):
        labels = {
            "viagens":              "Viagens",
            "localizacao":          "Localizacao",
            "eventos":              "Eventos",
            "calendario academico": "Calendario Academico",
            "avaliacoes":           "Avaliacoes",
            "esportes":             "Esportes",
            "monitoria":            "Monitoria",
            "projetos":             "Projetos",
            "disciplinas":          "Disciplinas",
        }
        return labels.get(key, key)


class LinkedResult:
    def __init__(self):
        self.head = None

    def add(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node
