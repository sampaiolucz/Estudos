# Exemplo de lista
cores = ["azul", "preto", "amarelo", "vermelho"]
cores_maiusculo = list(map(str.upper, cores))
print(cores_maiusculo [2])

numeros = ["2","4","6","8","10"]
numeros_int = list(map(int, numeros))
print(numeros_int)
numeros_x10 = list(map(lambda x:x *10, numeros_int))
print(numeros_x10)