# roda as palavras de obrigatorias.txt e proprias.txt e compara com o esperado
# uso: python testes/rodar_testes.py   (-v mostra o caminho)

import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "src"))

from ipv4_afd import processar, formatar_caminho  # noqa: E402

ARQUIVOS = ["obrigatorias.txt", "proprias.txt"]


def ler_casos(nome):
    casos = []
    with open(os.path.join(AQUI, nome), encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.rstrip("\r\n")
            if linha == "" or linha.startswith("#"):
                continue
            palavra, esperado = linha.split("\t")
            if palavra == "ε":
                palavra = ""
            casos.append((palavra, esperado))
    return casos


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    detalhado = "-v" in sys.argv
    total = acertos = 0
    for nome in ARQUIVOS:
        print(f"\n== {nome} ==")
        print(f"{'palavra':20} {'esperado':9} {'obtido':9} bateu?")
        for palavra, esperado in ler_casos(nome):
            aceita, caminho, _ = processar(palavra)
            obtido = "aceita" if aceita else "rejeita"
            ok = obtido == esperado
            total += 1
            acertos += ok
            rotulo = palavra if palavra else "ε (vazia)"
            print(f"{rotulo:20} {esperado:9} {obtido:9} {'OK' if ok else 'FALHOU'}")
            if detalhado or not ok:
                print(f"{'':20} {formatar_caminho(caminho)}")
    print(f"\n{acertos}/{total} testes bateram.")
    sys.exit(0 if acertos == total else 1)


if __name__ == "__main__":
    main()
