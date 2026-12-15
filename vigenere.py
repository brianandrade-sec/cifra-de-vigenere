import rich
from rich.markup import escape


ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

historia = [
    (
        "Os primeiros segredos (antes de Cristo)",
        "Por volta de [bold]1900 a.C.[/], um escriba egípcio gravou "
        "hieróglifos fora do comum no túmulo do nobre Khnumhotep II. Não "
        "era para esconder nada, mas é um dos primeiros registros de alguém"
        " [italic]alterando a escrita de propósito[/].\n\n"
        "Os espartanos usavam a [bold]cítala[/]: uma tira de couro enrolada"
        " num bastão. Escrevia-se ao longo do bastão e, desenrolada, a tira"
        " virava uma bagunça de letras. Só quem tivesse um bastão da mesma "
        "grossura conseguia ler. Isso é uma [cyan]cifra de transposição[/]:"
        " as letras são as mesmas, só mudam de lugar.\n\n"
        "Júlio César trocava cada letra pela que vem [bold]3 posições "
        "depois[/] no alfabeto (A vira D, B vira E...). É a [cyan]cifra de "
        "César[/], uma [cyan]substituição[/]. O problema: só existem 25 "
        "deslocamentos possíveis. Quem desconfiar do método testa todos em "
        "minutos."
    ),
    (
        "Al-Kindi e a arma secreta (século IX)",
        "Em Bagdá, no século IX, o sábio árabe [bold]Al-Kindi[/] escreveu "
        "um manuscrito sobre como decifrar mensagens. A ideia dele mudou a "
        "história:\n\n"
        "   [yellow]Em qualquer língua, algumas letras aparecem muito mais "
        "que outras.[/]\n\n"
        "No português, [bold]A, E e O[/] sozinhas são mais de 1/3 de todas "
        "as letras. Então, se no texto cifrado a letra mais comum é o "
        "[bold]X[/], o X provavelmente é um [bold]A[/] disfarçado. Isso é a"
        " [cyan]análise de frequência[/], e ela derruba qualquer cifra que "
        "troca sempre a mesma letra pela mesma letra.\n\n"
        "[dim]Curiosidade: o manuscrito ficou perdido por mais de mil anos "
        "e só foi reencontrado num arquivo em Istambul e publicado em "
        "1987.[/]\n\n"
        "[bold]Uma rainha perdeu a cabeça por isso.[/] Em 1586, Maria "
        "Stuart, rainha da Escócia, presa na Inglaterra, trocava cartas "
        "cifradas com conspiradores que queriam matar a rainha Elizabeth I."
        " O decifrador Thomas Phelippes quebrou a cifra com análise de "
        "frequência. As cartas viraram prova, e Maria foi executada em "
        "1587."
    ),
    (
        "A ideia genial: vários alfabetos (1467 - 1586)",
        "Para fugir da análise de frequência, a saída era fazer a mesma "
        "letra virar letras [bold]diferentes[/]. Isso se chama cifra "
        "[cyan]polialfabética[/]. Ela foi construída aos poucos:\n\n"
        "[yellow]c. 1467[/]  [bold]Leon Battista Alberti[/] (Itália) cria o"
        " [cyan]disco de cifra[/]: dois discos com alfabetos, um girando "
        "dentro do outro. De tempos em tempos ele girava o disco, trocando "
        "de alfabeto no meio da mensagem.\n\n"
        "[yellow]1518[/]  Sai o livro [italic]Polygraphia[/], do monge "
        "alemão [bold]Johannes Trithemius[/] (publicado depois da sua "
        "morte), com a [cyan]tabula recta[/]: uma tabela de 26 alfabetos, "
        "cada linha deslocada uma letra. É a famosa 'tabela de Vigenère'.\n\n"
        "[yellow]1553[/]  O italiano [bold]Giovan Battista Bellaso[/] tem a"
        " grande sacada: usar uma [bold]palavra-chave[/] para escolher a "
        "linha da tabela de cada letra. [green]Essa ideia, junto com a "
        "tabela de Trithemius, é a base deste programa.[/]\n\n"
        "[yellow]1586[/]  O francês [bold]Blaise de Vigenère[/] publica o "
        "[italic]Traicté des chiffres[/] com uma versão ainda mais forte, a"
        " [cyan]autochave[/], em que a própria mensagem vira parte da "
        "chave.\n\n"
        "[bold]Injustiça histórica:[/] no século XIX a cifra de Bellaso "
        "ficou conhecida com o nome de Vigenère, e assim ficou até hoje."
    ),
    (
        "'A cifra indecifrável'",
        "Durante quase [bold]300 anos[/] a cifra foi chamada de [italic]le "
        "chiffre indéchiffrable[/], a cifra indecifrável. Por quê?\n\n"
        "Com a chave [bold]LIMAO[/], o texto [bold]EEEEE[/] vira "
        "[green]PMQES[/]: cada E vira uma letra diferente, porque cada um é"
        " somado com uma letra diferente da chave:\n\n"
        "   E + L = [green]P[/]     E + I = [green]M[/]     E + M = "
        "[green]Q[/]     E + A = [green]E[/]     E + O = [green]S[/]\n\n"
        "A letra mais comum do português se espalha em várias letras e a "
        "contagem de Al-Kindi para de funcionar. Parecia o fim dos "
        "decifradores.\n\n"
        "[dim]Mesmo assim ela era pouco usada no dia a dia: dava trabalho e"
        " qualquer erro de uma letra bagunçava o resto da mensagem. "
        "Diplomatas preferiam cifras mais simples, os 'nomencladores'.[/]"
    ),
    (
        "A queda: Babbage e Kasiski (1854 - 1863)",
        "A cifra tem um ponto fraco: [bold]a chave se repete[/].\n\n"
        "Se a mesma palavra da mensagem cair no mesmo ponto da chave, ela "
        "vira o mesmo trecho cifrado. A distância entre essas repetições é "
        "[bold]múltipla do tamanho da chave[/]. Descobrindo o tamanho "
        "(digamos 5), separa-se o texto em 5 colunas: a 1ª, 6ª, 11ª "
        "letra... estão todas cifradas com a mesma letra da chave. Cada "
        "coluna vira [bold]uma simples cifra de César[/], e aí a análise de"
        " frequência de Al-Kindi volta a funcionar.\n\n"
        "[yellow]1854[/]  O inglês [bold]Charles Babbage[/], o mesmo que "
        "projetou os primeiros computadores mecânicos, quebra a cifra, mas "
        "[bold]não publica[/]. Uma hipótese é que o método foi mantido em "
        "segredo porque ele assessorava a Marinha britânica durante a "
        "Guerra da Crimeia.\n\n"
        "[yellow]1863[/]  O oficial prussiano [bold]Friedrich Kasiski[/] "
        "publica o método e leva a fama: hoje ele se chama [cyan]exame de "
        "Kasiski[/]."
    ),
    (
        "Na guerra: a cifra dos Confederados (1861 - 1865)",
        "Na Guerra Civil dos Estados Unidos, o exército do Sul (os "
        "[bold]Confederados[/]) cifrava mensagens com Vigenère usando um "
        "[bold]disco de latão[/].\n\n"
        "O erro deles: usaram quase sempre as mesmas três chaves durante "
        "toda a guerra:\n"
        "   [yellow]MANCHESTER BLUFF[/]   [yellow]COMPLETE VICTORY[/]   e, "
        "perto do fim, [yellow]COME RETRIBUTION[/]\n\n"
        "Os decifradores do Norte liam as mensagens com frequência. Lição "
        "que vale até hoje: [bold]uma cifra boa com uma chave mal cuidada "
        "não protege nada[/]."
    ),
    (
        "O herdeiro invencível: a cifra de uso único (1917)",
        "E se a chave fosse [bold]do tamanho da mensagem[/], "
        "[bold]totalmente aleatória[/] e [bold]usada uma única vez[/]?\n\n"
        "Então não existiria repetição para o Kasiski achar. Essa é a "
        "[cyan]cifra de uso único[/] (one-time pad), criada a partir do "
        "trabalho de [bold]Gilbert Vernam[/] em 1917 e de [bold]Joseph "
        "Mauborgne[/]. No fundo, é uma Vigenère levada ao extremo.\n\n"
        "Em 1949, [bold]Claude Shannon[/], o pai da teoria da informação, "
        "provou matematicamente que ela é [green]impossível de quebrar[/], "
        "desde que as três regras sejam seguidas.\n\n"
        "O problema é prático: como entregar uma chave enorme, em segredo, "
        "para o outro lado? Por isso ela ficou para usos especiais, como "
        "espiões e linhas diplomáticas."
    ),
    (
        "Das máquinas à internet (século XX até hoje)",
        "[bold]Enigma (1920-1945):[/] a máquina alemã da Segunda Guerra "
        "usava rotores que mudavam o alfabeto a cada tecla, uma Vigenère "
        "mecânica com uma chave gigantesca. Os poloneses, com [bold]Marian "
        "Rejewski[/], quebraram as primeiras versões nos anos 1930, e os "
        "ingleses de [bold]Bletchley Park[/], com [bold]Alan Turing[/], "
        "continuaram o trabalho durante a guerra. Esse esforço ajudou a "
        "criar os primeiros computadores.\n\n"
        "[bold]Anos 1970:[/] a criptografia vira matemática pura.\n"
        "   [yellow]1976[/]  Diffie e Hellman: dois desconhecidos combinam "
        "uma chave secreta por um canal aberto.\n"
        "   [yellow]1977[/]  RSA: chave pública (para trancar) e chave "
        "privada (para abrir).\n"
        "   [yellow]2001[/]  AES: o padrão usado hoje no mundo inteiro.\n\n"
        "Quando você vê o [green]cadeado[/] no navegador, abre o banco no "
        "celular ou manda mensagem no WhatsApp, é a criptografia moderna "
        "trabalhando. E a regra que [bold]Auguste Kerckhoffs[/] publicou em"
        " 1883 continua valendo: [bold]o segredo tem que estar na chave, "
        "não no método[/]."
    ),
    (
        "Curiosidade: a escultura da CIA",
        "Na sede da CIA, nos EUA, existe desde 1990 a escultura "
        "[bold]Kryptos[/], do artista Jim Sanborn: uma placa de cobre com "
        "4 mensagens cifradas, somando cerca de 870 letras.\n\n"
        "As duas primeiras partes usam uma [cyan]Vigenère com alfabeto "
        "embaralhado[/], com as chaves [yellow]PALIMPSEST[/] e "
        "[yellow]ABSCISSA[/]. Elas foram resolvidas nos anos 1990.\n\n"
        "A quarta parte (K4), com só 97 letras, passou 35 anos sem solução"
        " e virou um dos enigmas mais famosos do mundo. Em 2025, dois "
        "jornalistas acharam o texto de K4 em papéis do artista guardados "
        "no Smithsonian, ou seja, [bold]por pesquisa, não por "
        "criptoanálise[/]. O método usado para cifrar continua sem "
        "explicação pública, e o próprio Sanborn leiloou a solução completa"
        " em novembro de 2025.\n\n"
        "Quatrocentos anos depois de Bellaso, a ideia dele ainda desafia "
        "especialistas. E a lição do capítulo dos Confederados se repete: "
        "às vezes o ponto fraco não é a matemática, é onde o segredo foi "
        "guardado."
    ),
]


def validar_chave(chave):
    chave = chave.strip().upper()

    if not chave:
        return False

    return all(letra in ALFABETO for letra in chave)


def transformar_vigenere(mensagem, chave, modo):
    resultado = []
    indice_chave = 0

    for caractere in mensagem:
        letra = caractere.upper()

        if letra in ALFABETO:
            pos_mensagem = ALFABETO.index(letra)
            pos_chave = ALFABETO.index(
                chave[indice_chave % len(chave)]
            )

            nova_posicao = (
                pos_mensagem + modo * pos_chave
            ) % len(ALFABETO)

            nova_letra = ALFABETO[nova_posicao]

            if caractere.islower():
                nova_letra = nova_letra.lower()

            resultado.append(nova_letra)
            indice_chave += 1

        else:
            resultado.append(caractere)

    return "".join(resultado)


def criptografar(mensagem, chave):
    return transformar_vigenere(mensagem, chave.upper(), 1)


def descriptografar(mensagem, chave):
    return transformar_vigenere(mensagem, chave.upper(), -1)


def mostrar_titulo():
    rich.print()
    rich.print("[bold cyan]╔══════════════════════════════════════╗[/bold cyan]")
    rich.print("[bold cyan]║          CIFRA DE VIGENÈRE           ║[/bold cyan]")
    rich.print("[bold cyan]║     Introdução à Criptografia        ║[/bold cyan]")
    rich.print("[bold cyan]╚══════════════════════════════════════╝[/bold cyan]")


def mostrar_historia():
    rich.print()
    rich.print("[bold blue]HISTÓRIA DA CIFRA[/bold blue]")
    rich.print()
    rich.print(
        "A cifra de Vigenère é um método de criptografia "
        "que utiliza uma palavra-chave para transformar "
        "as letras de uma mensagem.\n"
    )

    rich.print(
        "Ela pertence à categoria das cifras de substituição "
        "polialfabética. Isso significa que uma mesma letra "
        "pode ser representada por letras diferentes, "
        "dependendo da chave utilizada.\n"
    )

    rich.print(
        "Apesar de levar o nome de Blaise de Vigenère, "
        "o método de chave repetida associado a essa cifra "
        "já havia sido descrito anteriormente por "
        "Giovan Battista Bellaso, em 1553.\n"
    )

    rich.print(
        "Durante muito tempo, esse método foi considerado "
        "extremamente difícil de decifrar."
    )

    menu_historia()


def menu_historia():
    while True:
        rich.print()
        rich.print("[bold blue]CAPÍTULOS[/bold blue]")

        opcoes = ["0"]

        for numero in range(len(historia)):
            titulo = historia[numero][0]
            rich.print(f"[cyan]{numero + 1}.[/cyan] {titulo}")
            opcoes.append(str(numero + 1))

        rich.print("[cyan]0.[/cyan] Voltar ao menu principal")

        opcao = perguntar_opcao(
            "[bold yellow]Qual capítulo deseja ler?[/bold yellow]",
            opcoes
        )

        if opcao == "0":
            break

        mostrar_capitulo(int(opcao) - 1)


def mostrar_capitulo(numero):
    titulo = historia[numero][0]
    texto = historia[numero][1]

    rich.print()
    rich.print(f"[bold blue]{titulo}[/bold blue]")
    rich.print()
    rich.print(texto)

    perguntar("\n[bold yellow]Aperte Enter para voltar aos capítulos[/bold yellow]")


def mostrar_exemplo():
    mensagem = "OI"
    chave = "SOL"

    criptografada = criptografar(mensagem, chave)
    descriptografada = descriptografar(criptografada, chave)

    rich.print()
    rich.print("[bold cyan]EXEMPLO DE CRIPTOGRAFIA[/bold cyan]")
    rich.print()
    rich.print(f"[bold white]Mensagem original:[/bold white] {mensagem}")
    rich.print(f"[bold white]Chave utilizada:[/bold white] {chave}")
    rich.print(f"[bold green]Mensagem criptografada:[/bold green] {criptografada}")
    rich.print(f"[bold magenta]Mensagem descriptografada:[/bold magenta] {descriptografada}")

    rich.print()
    rich.print("[bold cyan]PASSO A PASSO[/bold cyan]")
    for linha in passo_a_passo(mensagem, chave):
        rich.print(linha)


def passo_a_passo(mensagem, chave):
    """Mostra a conta de cada letra (A = 0, B = 1, ..., Z = 25)."""
    linhas = []
    indice_chave = 0

    for caractere in mensagem.upper():
        if caractere not in ALFABETO:
            continue

        letra_chave = chave[indice_chave % len(chave)]
        pos_m = ALFABETO.index(caractere)
        pos_c = ALFABETO.index(letra_chave)
        soma = pos_m + pos_c
        nova = ALFABETO[soma % len(ALFABETO)]

        linhas.append(
            f"{caractere} + {letra_chave} = {pos_m} + {pos_c} = {soma}, "
            f"{soma} % 26 = {soma % 26} = [bold green]{nova}[/bold green]"
        )
        indice_chave += 1

    return linhas


def solicitar_chave():
    while True:
        chave = perguntar("[bold yellow]Digite sua chave de criptografia:[/bold yellow]")

        if validar_chave(chave):
            return chave.upper()

        rich.print(
            "[bold red]Chave inválida! Utilize somente letras de A até Z.[/bold red]"
        )


def perguntar(mensagem):
    rich.print(mensagem, end=" ")
    return input().strip()


def perguntar_opcao(mensagem, opcoes, padrao=None):
    while True:
        opcao = perguntar(mensagem)

        if not opcao and padrao:
            opcao = padrao

        if opcao in opcoes:
            return opcao

        rich.print("[bold red]Opção inválida! Tente novamente.[/bold red]")


def executar_operacao(modo):
    rich.print()

    mensagem = perguntar("[bold cyan]Digite sua mensagem:[/bold cyan]")

    if not mensagem.strip():
        rich.print("[bold red]A mensagem não pode estar vazia.[/bold red]")
        return

    chave = solicitar_chave()

    if modo == "criptografar":
        resultado = criptografar(mensagem, chave)
        titulo = "MENSAGEM CRIPTOGRAFADA"
        cor = "green"

    else:
        resultado = descriptografar(mensagem, chave)
        titulo = "MENSAGEM DESCRIPTOGRAFADA"
        cor = "magenta"

    resultado_seguro = escape(resultado)

    rich.print()
    rich.print(f"[bold {cor}]════════ {titulo} ════════[/bold {cor}]")
    rich.print(f"[bold {cor}]{resultado_seguro}[/bold {cor}]")
    rich.print(f"[bold {cor}]══════════════════════════════════[/bold {cor}]")


def menu_criptografia():
    while True:
        rich.print()
        rich.print("[bold cyan]CENTRAL DE CRIPTOGRAFIA[/bold cyan]")
        rich.print("[cyan]1.[/cyan] Criptografar mensagem")
        rich.print("[cyan]2.[/cyan] Descriptografar mensagem")
        rich.print("[cyan]0.[/cyan] Voltar ao menu principal")

        opcao = perguntar_opcao(
            "[bold yellow]Escolha uma operação:[/bold yellow]",
            ["1", "2", "0"]
        )

        if opcao == "1":
            executar_operacao("criptografar")

        elif opcao == "2":
            executar_operacao("descriptografar")

        elif opcao == "0":
            break


def menu_principal():
    mostrar_titulo()

    while True:
        rich.print()
        rich.print("[bold cyan]MENU PRINCIPAL[/bold cyan]")
        rich.print("[cyan]1.[/cyan] Conhecer a história da cifra")
        rich.print("[cyan]2.[/cyan] Visualizar um exemplo")
        rich.print("[cyan]3.[/cyan] Utilizar o programa")
        rich.print("[cyan]0.[/cyan] Encerrar aplicação")

        opcao = perguntar_opcao(
            "[bold yellow]O que deseja fazer?[/bold yellow]",
            ["1", "2", "3", "0"],
            "3"
        )

        if opcao == "1":
            mostrar_historia()

        elif opcao == "2":
            mostrar_exemplo()

        elif opcao == "3":
            menu_criptografia()

        elif opcao == "0":
            rich.print()
            rich.print(
                "[bold green]Obrigado por utilizar a Cifra de Vigenère![/bold green]"
            )
            break


if __name__ == "__main__":
    try:
        menu_principal()

    except KeyboardInterrupt:
        rich.print("\n[bold red]Programa encerrado pelo usuário.[/bold red]")
