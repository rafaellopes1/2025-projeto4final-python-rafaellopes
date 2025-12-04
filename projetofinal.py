'''
Programa: Forca 
Data: 2025.12.03
Estudante: Rafael Lopes
(Ajuda de IA)
'''
# Objetivo: Tentar descobrir a palavra com algumas tentativas.

# 7. Sub-rotina: mostra o progresso da palavra.
def exibir(palavra, certas):
    txt = ""
    for l in palavra:     # 5. Estrutura de repetição (for)
        txt += l if l in certas else "_" # Função de validação de CPF adaptada de [Chatgpt.com]
    print("Palavra:", txt)


def jogar():
    # 1. Variáveis e tipos de dados: string, inteiro, lista.
    palavra = "python"
    tentativas = 5
    certas = []

    # 5. Estrutura de repetição: repete enquanto houver tentativas.
    while tentativas > 0:
        exibir(palavra, certas)

        # 3. Entrada de dados
        chute = input("Letra: ")

        # 6. Decisão: verifica se acertou
        if chute in palavra:
            certas.append(chute)
        else:
            tentativas -= 1      # 2. Operadores aritméticos
            print("Errou! Faltam", tentativas)

        # 6. Decisão: checa vitória
        if all(l in certas for l in palavra):
            print("Você ganhou!")
            return

    # 4. Saída final
    print("Perdeu! A palavra era:", palavra)

# Comeca o jogo
jogar()