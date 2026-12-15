# Cifra de Vigenère

Programa de terminal em Python para criptografar e descriptografar mensagens com a cifra de Vigenère.

Fiz esse projeto para estudar criptografia. Além de usar a cifra, o programa tem uma parte que conta um pouco da história dela e um exemplo pronto para ver o resultado.

## Como rodar

Precisa do Python 3 e da biblioteca `rich` (usada para as cores no terminal).

```
pip install -r requirements.txt
python vigenere.py
```

## O que dá para fazer

- Criptografar uma mensagem com uma chave
- Descriptografar uma mensagem com a mesma chave
- Ver um exemplo pronto, com a conta de cada letra passo a passo
- Ler a história da criptografia em 9 capítulos, do Egito antigo até hoje

## Como funciona

Cada letra vira um número de 0 a 25 (A = 0, B = 1, ..., Z = 25).

Para criptografar, soma a posição da letra da mensagem com a posição da letra da chave. Se passar de 25, volta para o começo do alfabeto (é o `% 26` no código). Para descriptografar, faz a conta ao contrário, subtraindo.

A chave se repete até cobrir a mensagem inteira. Espaços, números, pontuação e letras com acento (á, ç, õ...) não mudam, e a chave só avança quando a letra é de A a Z. Letras minúsculas continuam minúsculas.

Exemplo com a chave `SOL`:

```
Mensagem:  OI
Chave:     SO
Resultado: GW
```

O + S = 14 + 18 = 32, 32 % 26 = 6 = G
I + O = 8 + 14 = 22 = W

A chave só aceita letras de A a Z.

## Por que ela não é segura hoje

A chave se repete. Com um texto cifrado grande, dá para descobrir o tamanho da chave pelas repetições (o exame de Kasiski, de 1863) e depois quebrar cada coluna com análise de frequência. Por isso o projeto é para estudo: para proteger dados de verdade se usa criptografia moderna, como o AES.

## Testes

```
python -m unittest
```

Os testes conferem o exemplo do README, o exemplo da chave `LIMAO` que aparece na história, a ida e volta (criptografar e descriptografar devolve a mensagem original) e a validação da chave.
