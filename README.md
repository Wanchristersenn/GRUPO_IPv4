# Tema 14 - Endereços IPv4 (AFD)

Linguagens Formais e Autômatos - Prof. Dr. Leonardo Angelo - 2026.2

Aluno: Wanchristersenn Victtor da Silva Ideão - matrícula 34281291

## Requisitos

Python 3.8 ou mais novo, sem bibliotecas extras.
No Linux/macOS pode ser preciso usar `python3` no lugar de `python`.

## Como rodar

Abra o terminal na pasta do projeto (a que tem este README) e rode:

```
python src/ipv4_afd.py 192.168.0.1 256.1.1.1
```

Sem argumentos, o programa lê um endereço por linha (linha em branco sai):

```
python src/ipv4_afd.py
```

Para ver a tabela de transição e o significado dos estados:

```
python src/ipv4_afd.py --tabela
```

## Testes

```
python testes/rodar_testes.py
```

Mostra o esperado, o obtido e se bateu para cada palavra. Com `-v` mostra o caminho de estados também.

## Pastas

```
src/ipv4_afd.py          código do autômato
testes/obrigatorias.txt  palavras obrigatórias do tema
testes/proprias.txt      22 palavras de teste (10 aceitas, 12 rejeitadas)
testes/rodar_testes.py   roda todos os testes
docs/relatorio.pdf       relatório
docs/diagrama.png        diagrama do autômato
```
