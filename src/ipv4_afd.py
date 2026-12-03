# Tema 14 - AFD para enderecos IPv4
# 4 numeros de 0 a 255 separados por ponto, sem zero a esquerda (0 sozinho pode).

import sys

# alfabeto
ALFABETO = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]

# 3 e 4 vao sempre pro mesmo estado, 6 a 9 tambem, entao viram uma coluna so
CLASSE = {
    "0": "0",
    "1": "1",
    "2": "2",
    "3": "3-4", "4": "3-4",
    "5": "5",
    "6": "6-9", "7": "6-9", "8": "6-9", "9": "6-9",
    ".": ".",
}
COLUNAS = ["0", "1", "2", "3-4", "5", "6-9", "."]

# estados: 6 por octeto (q0-q5 octeto 1, q6-q11 octeto 2, q12-q17 octeto 3, q18-q23 octeto 4)
POCO = "qerro"

ESTADOS = [f"q{i}" for i in range(24)] + [POCO]

PAPEL = [
    "início do octeto: nenhum dígito lido",
    "leu '1': ainda cabem até 2 dígitos (1, 1x, 1xx)",
    "leu '2': o próximo dígito decide (20-24, 25, 26-29)",
    "leu '25': cabe mais um dígito de 0 a 5",
    "cabe exatamente mais um dígito qualquer (leu 3-9, 1x ou 20-24)",
    "octeto completo: nenhum dígito a mais cabe (0, 26-29, 30-99, 100-255)",
]

SIGNIFICADO = {}
for k in range(4):
    for i in range(6):
        SIGNIFICADO[f"q{6 * k + i}"] = f"octeto {k + 1}, {PAPEL[i]}"
SIGNIFICADO[POCO] = "poço: a palavra já não pode ser aceita"

ESTADO_INICIAL = "q0"
ESTADOS_FINAIS = {"q19", "q20", "q21", "q22", "q23"}

# funcao de transicao
#                0        1        2        3-4      5        6-9      .
DELTA = {
    # octeto 1
    "q0":  {"0": "q5",  "1": "q1",  "2": "q2",  "3-4": "q4",  "5": "q4",  "6-9": "q4",  ".": POCO},
    "q1":  {"0": "q4",  "1": "q4",  "2": "q4",  "3-4": "q4",  "5": "q4",  "6-9": "q4",  ".": "q6"},
    "q2":  {"0": "q4",  "1": "q4",  "2": "q4",  "3-4": "q4",  "5": "q3",  "6-9": "q5",  ".": "q6"},
    "q3":  {"0": "q5",  "1": "q5",  "2": "q5",  "3-4": "q5",  "5": "q5",  "6-9": POCO,  ".": "q6"},
    "q4":  {"0": "q5",  "1": "q5",  "2": "q5",  "3-4": "q5",  "5": "q5",  "6-9": "q5",  ".": "q6"},
    "q5":  {"0": POCO,  "1": POCO,  "2": POCO,  "3-4": POCO,  "5": POCO,  "6-9": POCO,  ".": "q6"},
    # octeto 2
    "q6":  {"0": "q11", "1": "q7",  "2": "q8",  "3-4": "q10", "5": "q10", "6-9": "q10", ".": POCO},
    "q7":  {"0": "q10", "1": "q10", "2": "q10", "3-4": "q10", "5": "q10", "6-9": "q10", ".": "q12"},
    "q8":  {"0": "q10", "1": "q10", "2": "q10", "3-4": "q10", "5": "q9",  "6-9": "q11", ".": "q12"},
    "q9":  {"0": "q11", "1": "q11", "2": "q11", "3-4": "q11", "5": "q11", "6-9": POCO,  ".": "q12"},
    "q10": {"0": "q11", "1": "q11", "2": "q11", "3-4": "q11", "5": "q11", "6-9": "q11", ".": "q12"},
    "q11": {"0": POCO,  "1": POCO,  "2": POCO,  "3-4": POCO,  "5": POCO,  "6-9": POCO,  ".": "q12"},
    # octeto 3
    "q12": {"0": "q17", "1": "q13", "2": "q14", "3-4": "q16", "5": "q16", "6-9": "q16", ".": POCO},
    "q13": {"0": "q16", "1": "q16", "2": "q16", "3-4": "q16", "5": "q16", "6-9": "q16", ".": "q18"},
    "q14": {"0": "q16", "1": "q16", "2": "q16", "3-4": "q16", "5": "q15", "6-9": "q17", ".": "q18"},
    "q15": {"0": "q17", "1": "q17", "2": "q17", "3-4": "q17", "5": "q17", "6-9": POCO,  ".": "q18"},
    "q16": {"0": "q17", "1": "q17", "2": "q17", "3-4": "q17", "5": "q17", "6-9": "q17", ".": "q18"},
    "q17": {"0": POCO,  "1": POCO,  "2": POCO,  "3-4": POCO,  "5": POCO,  "6-9": POCO,  ".": "q18"},
    # octeto 4 (ponto aqui vai pro erro)
    "q18": {"0": "q23", "1": "q19", "2": "q20", "3-4": "q22", "5": "q22", "6-9": "q22", ".": POCO},
    "q19": {"0": "q22", "1": "q22", "2": "q22", "3-4": "q22", "5": "q22", "6-9": "q22", ".": POCO},
    "q20": {"0": "q22", "1": "q22", "2": "q22", "3-4": "q22", "5": "q21", "6-9": "q23", ".": POCO},
    "q21": {"0": "q23", "1": "q23", "2": "q23", "3-4": "q23", "5": "q23", "6-9": POCO,  ".": POCO},
    "q22": {"0": "q23", "1": "q23", "2": "q23", "3-4": "q23", "5": "q23", "6-9": "q23", ".": POCO},
    "q23": {"0": POCO,  "1": POCO,  "2": POCO,  "3-4": POCO,  "5": POCO,  "6-9": POCO,  ".": POCO},
    # poco
    POCO:  {"0": POCO,  "1": POCO,  "2": POCO,  "3-4": POCO,  "5": POCO,  "6-9": POCO,  ".": POCO},
}


def delta(estado, simbolo):
    # simbolo fora do alfabeto vai pro poco
    if simbolo not in CLASSE:
        return POCO
    return DELTA[estado][CLASSE[simbolo]]


def processar(palavra):
    # retorna (aceita, caminho, motivo do erro)
    estado = ESTADO_INICIAL
    caminho = [estado]
    erro = None
    for posicao, simbolo in enumerate(palavra, start=1):
        anterior = estado
        estado = delta(estado, simbolo)
        caminho.append(estado)
        if estado == POCO and anterior != POCO:
            if simbolo not in CLASSE:
                erro = f"símbolo '{simbolo}' fora do alfabeto na posição {posicao}"
            else:
                erro = f"'{simbolo}' na posição {posicao} não tem transição a partir de {anterior}"
    aceita = estado in ESTADOS_FINAIS
    if not aceita and erro is None:
        if palavra == "":
            erro = "palavra vazia"
        else:
            erro = f"a palavra terminou em {estado} ({SIGNIFICADO[estado]}), que não é final"
    return aceita, caminho, erro


def formatar_caminho(caminho):
    return " → ".join(caminho)


def imprimir_tabela():
    print("δ: estados nas linhas, símbolos nas colunas  (→ inicial, * final)\n")
    cabecalho = f"{'':8}" + "".join(f"{c:>8}" for c in COLUNAS)
    print(cabecalho)
    print("-" * len(cabecalho))
    for estado in ESTADOS:
        marca = "→" if estado == ESTADO_INICIAL else ("*" if estado in ESTADOS_FINAIS else " ")
        linha = f"{marca} {estado:6}" + "".join(f"{DELTA[estado][c]:>8}" for c in COLUNAS)
        print(linha)
    print("\nSignificado dos estados:")
    for estado in ESTADOS:
        print(f"  {estado:6} {SIGNIFICADO[estado]}")


def mostrar(palavra):
    aceita, caminho, erro = processar(palavra)
    rotulo = palavra if palavra != "" else "ε (vazia)"
    if aceita:
        print(f"{rotulo}: ACEITA (endereço IPv4 válido)")
    else:
        print(f"{rotulo}: REJEITA ({erro})")
    print(f"  caminho: {formatar_caminho(caminho)}")


def main(argumentos):
    if argumentos and argumentos[0] in ("-t", "--tabela"):
        imprimir_tabela()
        return
    if argumentos and argumentos[0] in ("-h", "--help"):
        print("uso: python src/ipv4_afd.py [--tabela] [endereço ...]")
        print("     sem argumentos, lê um endereço por linha da entrada padrão")
        return
    if argumentos:
        for palavra in argumentos:
            mostrar(palavra)
        return
    interativo = sys.stdin.isatty()
    if interativo:
        print("Digite um endereço por linha (linha em branco ou Ctrl+C para sair).")
    try:
        for linha in sys.stdin:
            palavra = linha.rstrip("\r\n")
            if interativo and palavra == "":
                break
            mostrar(palavra)
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
