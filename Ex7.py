valores = [[], [], []]
total = [[], [], []]
for time in range (3):
    def posto1():
        p1 = int(input(f"Insira seu nome: "))
        p2 = int(input(f"Insira seu nome: "))
        p3 = int(input(f"Insira seu nome: "))
        return p1, p2, p3

    x, y ,z = posto1()
    valores[0].append(x)
    valores[1].append(y)
    valores[2].append(z)

    def total1(x, y, z):
        total_x = sum(x)
        total_y = sum(y)
        total_z = sum(z)
        return total_x, total_y, total_z


print(valores[0])
print(valores[1])
print(valores[2])
print(total, 0)
print(total, 1)
print(total, 2)
