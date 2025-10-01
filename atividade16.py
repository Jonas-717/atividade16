# Converta a tupla (5, 8, 12) em uma lista, adicione o número 20 e converta de volta em tupla.

tupla1 = (5, 8, 12)
print("A tupla original : ", tupla1)

lista = list(tupla1)
print("Converção de tupla para lista : ", lista)

lista.append(20)
print("Lista com o número 20 : ", lista)

tupla2 = tuple(lista)
print("Coverção de lista para tupla : ", tupla2)