def dodatnie(liczby):
    lista_dodatnie = []
    for i in range(len(liczby)):
        if liczby[i] > 0:
            lista_dodatnie.append(liczby[i])
    return lista_dodatnie


lista = []
n = int(input())
for i in range(n):
    a = int(input())
    lista.append(a)

print("Oryginalna:", lista)
print("Dodatnie:", dodatnie(lista))