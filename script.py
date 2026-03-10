# This is a sample Python scri# Ex.1 = Estrutura de árvore binária do ex.1 da lousa

vestuario = {
    "categoria_principal": ["eletronicos", "vestuário"],
    "eletronicos":["celulares", "TVs"],
    "celulares": ["android", "IOS"],
    "android":[],
    "IOS": [],
    "TVs": [],
    "vestuário": ["Masc", "Fem"],
    "Masc": [],
    "Fem":[]
}

print(vestuario)

print("============================================================================================================ ")

amizades = {
    "Alice": ["Bob", "Charlie"],
    "Bob": ["Alice", "Diana"],
    "Charlie": ["Alice", "Diana"],
    "Diana": ["Bob", "Charlie", "Eve"],
    "Eve": ["Diana"]
}
print (amizades)
#Operações com conjunto
#Descobrir amigos em comum entre Bob e Charlie

amigos_bob = set(amizades["Bob"])
amigos_charlie = set (amizades["Charlie"])
comuns = amigos_bob & amigos_charlie
print("Amigos em comum: ", comuns)


#Quem são os amigos diferentes entre Alice e Diana?
amigosa = set(amizades["Alice"])
amigosd = set(amizades["Diana"])
ncomuns = amigosd - amigosa
print("Amigos que não são comuns: ",ncomuns)


print("==============================================================================================================")
#Busca m largura
from collections import deque
grafo = {
    'A':['B', 'C'],
    'B':['D', 'E'],
    'C': ['F'],
    'D':[],
    'E': ['F'],
    'F': []
}

def bfs(arfo, inicio):
    visitados = set()
    fila = deque([inicio])

    while fila:
        vertice = fila.popleft()
