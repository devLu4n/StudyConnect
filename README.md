# StudyConnect

O **StudyConnect** é uma rede social acadêmica executada pelo terminal. O sistema foi desenvolvido como projeto final avaliativo da disciplina de **Estrutura de Dados**, do curso de **Ciência da Computação da Universidade Federal de Alagoas (UFAL)**, no semestre letivo **2025.1**.

O objetivo do projeto é aplicar, de maneira prática, diferentes estruturas de dados na construção de uma plataforma em que estudantes possam criar perfis, publicar conteúdos, formar conexões e acompanhar um feed personalizado.

## Funcionalidades

- Criação de conta e autenticação de usuários;
- Edição de perfil, incluindo biografia e instituição;
- Seleção e atualização de interesses acadêmicos e pessoais;
- Criação, edição e exclusão de publicações;
- Histórico de alterações e opção para desfazer a última edição ou exclusão;
- Feed personalizado, ordenado pela relevância das publicações para os interesses do usuário;
- Adição e visualização de amigos;
- Sugestões de novas conexões com base em amigos em comum;
- Exploração da rede de amizades;
- Busca de usuários e listagem por popularidade;
- Ranking dos cinco usuários com mais conexões.

## Estruturas de dados utilizadas

### Tabela hash

Armazena e localiza os usuários pelo nome de usuário. As colisões são tratadas por encadeamento com listas ligadas. A tabela também realiza redimensionamento quando atinge 75% de ocupação, redistribuindo os usuários entre as novas posições.

### Lista encadeada

É utilizada como estrutura base em diferentes partes do sistema, como no armazenamento de publicações, interesses, usuários, vizinhos do grafo e resultados de consultas. Os elementos são conectados por nós que guardam o dado e uma referência para o próximo nó.

### Pilha

Mantém o histórico das edições e exclusões de publicações. Como segue o princípio **LIFO** (*Last In, First Out*), a alteração mais recente é a primeira a ser recuperada pela funcionalidade de desfazer.

### Grafo não direcionado

Representa a rede de amizades. Cada usuário é um vértice e cada amizade forma uma aresta bidirecional. O grafo permite consultar amigos, sugerir conexões por amigos em comum e explorar usuários conectados.

### Fila e busca em largura (BFS)

A exploração da rede utiliza a busca em largura (**BFS**). Uma lista encadeada atua como fila para visitar os usuários por níveis, enquanto outra registra os vértices já visitados. O grafo também possui uma implementação de busca pelo menor caminho entre dois usuários.

### Heap máximo

Organiza o feed personalizado por prioridade. Cada publicação recebe uma pontuação calculada a partir das palavras-chave relacionadas aos interesses selecionados pelo usuário. O heap máximo mantém no topo a publicação com maior relevância e permite extrair o feed em ordem decrescente de pontuação.

### Árvore AVL

Indexa os usuários pela popularidade, medida pela quantidade de amigos. Por ser uma árvore binária de busca autobalanceada, utiliza rotações para manter sua altura controlada após inserções e remoções. Ela é usada para listar os usuários por popularidade e gerar o ranking dos cinco mais conectados.

## Tecnologias

- Python 3;
- Aplicação de linha de comando;
- Implementações próprias das estruturas de dados, sem bibliotecas externas.

## Como executar

É necessário ter o Python 3 instalado. No diretório do projeto, execute:

```bash
python main.py
```

No Windows, caso o comando `python` não esteja disponível, utilize:

```bash
py main.py
```

Os dados são mantidos em memória durante a execução e não são persistidos após o encerramento do programa.

## Organização do projeto

```text
StudyConnect/
├── main.py
├── CmdLine.py
└── classes/
    ├── App.py
    ├── AVLTree.py
    ├── FeedHeap.py
    ├── Friends.py
    ├── Graph.py
    ├── HashTableUsers.py
    ├── LinkedList.py
    ├── Node.py
    ├── Posts.py
    ├── Stack.py
    └── User.py
```

## Contexto acadêmico

Projeto final avaliativo da disciplina de **Estrutura de Dados** — Ciência da Computação, UFAL, semestre **2025.1**.
