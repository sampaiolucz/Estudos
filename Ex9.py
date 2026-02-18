from sys import getsizeof

postos = [x *+ 0.2 for x in range(64)]
print(getsizeof(postos))

postos2 = (x *+ 0.2 for x in range(64))
print(list(filter(lambda x: x > 4, postos2)))
print(getsizeof(postos2))