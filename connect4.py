import time
import os
from colorama import init, Fore

init(autoreset=True)

LINHAS   = 6
COLUNAS  = 7
VAZIO    = 0
VERMELHO = 1
AZUL     = 2

PECA = {
    VAZIO:    Fore.WHITE + "⬤",
    VERMELHO: Fore.RED   + "⬤",
    AZUL:     Fore.CYAN  + "⬤",
}

print(Fore.YELLOW + "=" * 42)
print(Fore.YELLOW + "        CONNECT 4  (Ligue 4) 🔴🔵")
print(Fore.YELLOW + "=" * 42)
print(Fore.WHITE  + "Pontos: Vertical(+1) | Diagonal(+1) | Horizontal(0)")
print()

jogador1 = input(Fore.RED  + "Nome do Jogador 1 (Vermelho): ")
jogador2 = input(Fore.CYAN + "Nome do Jogador 2 (Azul):     ")
print()

tempo_inicial = time.time()

grade = []
for i in range(LINHAS):
    grade.append([VAZIO] * COLUNAS)

pontos = {VERMELHO: 0, AZUL: 0}
nomes  = {VERMELHO: jogador1, AZUL: jogador2}


def limpar():
    os.system("cls" if os.name == "nt" else "clear")


def mostrar_tabuleiro():
    print()
    print(Fore.YELLOW + "  " + "  ".join(str(c + 1) for c in range(COLUNAS)))
    print(Fore.YELLOW + "  " + "─" * (COLUNAS * 3 - 1))
    for linha in range(LINHAS):
        print(Fore.YELLOW + " |", end="")
        for col in range(COLUNAS):
            print(" " + PECA[grade[linha][col]], end="")
        print(Fore.YELLOW + " |")
    print(Fore.YELLOW + "  " + "─" * (COLUNAS * 3 - 1))
    print()


def mostrar_status(jogador):
    cor = Fore.RED if jogador == VERMELHO else Fore.CYAN
    print(Fore.RED  + f"  {jogador1}: {pontos[VERMELHO]} pt  " +
          Fore.CYAN + f"  {jogador2}: {pontos[AZUL]} pt")
    print(cor + f"  Vez de: {nomes[jogador]}")


def coluna_valida(col):
    return 0 <= col < COLUNAS and grade[0][col] == VAZIO


def soltar_peca(col, jogador):
    for linha in range(LINHAS - 1, -1, -1):
        if grade[linha][col] == VAZIO:
            grade[linha][col] = jogador
            return linha
    return -1


def pedir_coluna(jogador):
    cor = Fore.RED if jogador == VERMELHO else Fore.CYAN
    while True:
        try:
            entrada = input(cor + f"  {nomes[jogador]}, escolha a coluna (1-{COLUNAS}): ")
            col = int(entrada) - 1
            if coluna_valida(col):
                return col
            elif 0 <= col < COLUNAS:
                print(Fore.RED + "  Coluna cheia! Escolha outra.")
            else:
                print(Fore.RED + f"  Digite um numero entre 1 e {COLUNAS}.")
        except ValueError:
            print(Fore.RED + "  Entrada invalida. Digite apenas o numero da coluna.")


def quatro_seguidos(jogador, vals):
    cont = 0
    for v in vals:
        cont = cont + 1 if v == jogador else 0
        if cont == 4:
            return True
    return False


def checar_vertical(jogador):
    for col in range(COLUNAS):
        vals = [grade[l][col] for l in range(LINHAS)]
        if quatro_seguidos(jogador, vals):
            return True
    return False


def checar_diagonal(jogador):
    for l in range(LINHAS - 3):
        for c in range(COLUNAS - 3):
            if quatro_seguidos(jogador, [grade[l+i][c+i] for i in range(4)]):
                return True
    for l in range(3, LINHAS):
        for c in range(COLUNAS - 3):
            if quatro_seguidos(jogador, [grade[l-i][c+i] for i in range(4)]):
                return True
    return False


def checar_horizontal(jogador):
    for linha in range(LINHAS):
        if quatro_seguidos(jogador, grade[linha]):
            return True
    return False


def checar_vitoria(jogador):
    if checar_vertical(jogador):
        pontos[jogador] += 1
        return True, 1, "Vertical (|)"
    if checar_diagonal(jogador):
        pontos[jogador] += 1
        return True, 1, "Diagonal (/)"
    if checar_horizontal(jogador):
        return True, 0, "Horizontal (-)"
    return False, 0, ""


def tabuleiro_cheio():
    return all(grade[0][c] != VAZIO for c in range(COLUNAS))


def resetar_grade():
    for i in range(LINHAS):
        for j in range(COLUNAS):
            grade[i][j] = VAZIO


def salvar_e_mostrar_ranking(duracao):
    dados = []
    if os.path.isfile("ranking.txt"):
        with open("ranking.txt", "r", encoding="utf-8") as arq:
            dados = arq.readlines()

    with open("ranking.txt", "a+", encoding="utf-8") as arq:
        arq.write(f"{jogador1};{pontos[VERMELHO]};{int(duracao)}\n")
        arq.write(f"{jogador2};{pontos[AZUL]};{int(duracao)}\n")

    dados.append(f"{jogador1};{pontos[VERMELHO]};{int(duracao)}\n")
    dados.append(f"{jogador2};{pontos[AZUL]};{int(duracao)}\n")

    ranking = sorted(
        dados,
        key=lambda x: (int(x.split(';')[1]), -int(x.split(';')[2])),
        reverse=True
    )

    print()
    print(Fore.YELLOW + "=" * 46)
    print(Fore.YELLOW + "--------< RANKING DOS JOGADORES >--------")
    print(Fore.YELLOW + "=" * 46)
    print(Fore.CYAN   + "No  Nome......................  Pontos  Tempo")

    posicao = 0
    for linha in ranking:
        partes = linha.strip().split(";")
        posicao += 1
        eh_desta_sessao = (
            partes[0] in (jogador1, jogador2) and
            int(partes[2]) == int(duracao)
        )
        linha_fmt = (f"{posicao:2d}  {partes[0]:25s}  "
                     f"{int(partes[1]):6d}  {int(partes[2]):4d} seg")
        if eh_desta_sessao:
            print(Fore.RED + linha_fmt)
        else:
            print(linha_fmt)


jogador_atual = VERMELHO

while True:
    resetar_grade()
    rodada_ativa = True

    while rodada_ativa:
        limpar()
        mostrar_status(jogador_atual)
        mostrar_tabuleiro()

        col = pedir_coluna(jogador_atual)
        soltar_peca(col, jogador_atual)

        venceu, pts_ganhos, tipo = checar_vitoria(jogador_atual)

        if venceu:
            limpar()
            mostrar_status(jogador_atual)
            mostrar_tabuleiro()
            cor = Fore.RED if jogador_atual == VERMELHO else Fore.CYAN
            pts_str = f"+{pts_ganhos} ponto" if pts_ganhos > 0 else "sem ponto (horizontal)"
            print(cor + f"  Jogador {nomes[jogador_atual]} venceu! [{tipo} - {pts_str}]")
            rodada_ativa = False

        elif tabuleiro_cheio():
            limpar()
            mostrar_tabuleiro()
            print(Fore.WHITE + "  Empate! Tabuleiro cheio.")
            rodada_ativa = False

        else:
            jogador_atual = AZUL if jogador_atual == VERMELHO else VERMELHO

    print()
    continuar = input(Fore.YELLOW + "  Nova rodada? (S/N): ").strip().upper()
    if continuar != "S":
        break

    jogador_atual = AZUL if jogador_atual == VERMELHO else VERMELHO

tempo_final = time.time()
duracao = tempo_final - tempo_inicial

print()
print(Fore.YELLOW + "=" * 42)
print(Fore.RED    + f"  {jogador1}: {pontos[VERMELHO]} ponto(s)")
print(Fore.CYAN   + f"  {jogador2}: {pontos[AZUL]} ponto(s)")
print(Fore.WHITE  + f"  Duracao total: {duracao:.0f} segundos")
print(Fore.YELLOW + "=" * 42)

salvar_e_mostrar_ranking(duracao)
