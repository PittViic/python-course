""" 
List Comprehension

 - Utilizando list comprehension podemos gerar novas listas com dados processados a partir de outro iteravel.
 
 # Sintaxe da List Comprehension
 
 [ dado for dado in iteravel ]
 
"""

# Exemplos 01

numeros  = [1, 2, 3, 4, 5]
res = [numero * 10 for numero in numeros]
print(res) 

print([numero * 2 for numero in [1, 2, 3, 4, 5]])

# Exemplo 02

nome = 'Geek University'
print([letra.upper() for letra in nome])

# Exemplo 03

amigos = ['maria', 'julia', 'pedro', 'guilherme', 'vanessa']
print([len(nome) > 5 for nome in amigos])

def caixa_alta(nome):
    nome = nome.replace(nome[0], nome[0].upper())
    return nome

print([caixa_alta(amigo) for amigo in amigos])