""" 
List Comprehension

Nós podemos adicionar estruturas condicionais lógicas às nossas List Comprehensions
"""

# Exemplo 01

numeros = [1, 2, 3, 4, 5, 6, 7, 8]

pares = [numero for numero in numeros if numero % 2 == 0]
impares = [numero for numero in numeros if numero % 2 != 0]

print(pares)
print(impares)

# Refatorar

pares = [numero for numero in numeros if not numero % 2] # 0 = False (nega e fica true)
impares = [numero for numero in numeros if numero % 2]   # 1 = True

print(pares)
print(impares)

# Exemplo 02

res = [numero * 2 if numero % 2 == 0 else numero / 2 for numero in numeros]
print(res)