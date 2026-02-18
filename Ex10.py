from datetime import datetime

class Funcionarios:

    def __init__(self, nome, sobrenome, data_nascimento):
        self.nome = nome
        self.sobrenome = sobrenome
        self.data_nascimento = data_nascimento
    def nome_completo(self):
        return self.nome + " " + self.sobrenome
    def idade(self):
        ano_atual = datetime.now().year
        self.data_nascimento = int(ano_atual - self.data_nascimento)
        return self.data_nascimento

usuario1 = Funcionarios("Helena", "Sampaio", 2019)
usuario2 = Funcionarios("Livia", "Sampaio", 2021)

print(Funcionarios.idade(usuario1))
print(Funcionarios.idade(usuario2))
