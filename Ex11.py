# Declaração e atribuição de variáveis
nome = "Lucas"  # Variável string
peso = 75  # Variável numérica int
altura = 1.80  # Variável float

# Conversão de tipos
peso_str = str(peso)  # Conversão de inteiro para string
altura_int = int(altura)  # Conversão de float para inteiro (truncamento)
idade = "27.5"
idade_float = float(idade)  # Conversão de string para float

# Exemplo de escopo
def peso_jejum():
    peso = 72
    print("Meu peso em jejum", peso)

peso_jejum()

print("Meu peso normal", peso)