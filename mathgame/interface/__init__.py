def titulo(txt):
    tamanho = len(txt) + 12
    print("=" * tamanho)
    print(f"      {txt}      ")
    print("=" * tamanho + "\n")

def menu():
    operacao = ["Adição", "Subtração", "Multiplicação", "Divisão", "Sequências Lógicas"]
    for indice, nome in enumerate(operacao, start=1):
        print(f"\033[1;33m{indice}\033[m - \033[1;34m{nome}\033[m")

def dificuldade():
    nivel = ["Fácil", "Médio", "Difícil"]
    for indice, nome in enumerate(nivel, start=1):
        print(f"\033[1;33m{indice}\033[m - \033[1;34m{nome}\033[m")
