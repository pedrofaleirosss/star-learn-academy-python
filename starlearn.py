from collections import deque


# ============================================================
# STARLEARN ACADEMY
# Global Solution: Space Connect
# Disciplina: Dynamic Programming
#
# Problema:
# Muitos estudantes e usuários interessados em tecnologia possuem
# pouco acesso a uma educação prática, organizada e interativa sobre
# indústria espacial, tecnologias orbitais, dados espaciais e carreiras
# da economia espacial.
#
# Solução:
# O StarLearn Academy organiza conteúdos educacionais sobre espaço
# em trilhas e missões gamificadas. Neste programa, utilizamos um
# grafo para representar a conexão entre mais de 30 missões, uma fila
# para organizar a ordem de estudos e uma pilha para organizar a revisão.
#
# Estruturas utilizadas:
# - Grafo: representa missões e seus caminhos de aprendizagem.
# - Fila: representa a sequência recomendada de estudos.
# - Pilha: representa a ordem de revisão, começando pelo último conteúdo estudado.
# ============================================================


def criar_missoes():
    """
    Cria mais de 30 informações/missões relacionadas à plataforma StarLearn Academy.
    Cada missão possui tema, dificuldade, ODS relacionada e pontuação.
    """

    missoes = {
        "INICIO": {
            "titulo": "Boas-vindas ao StarLearn Academy",
            "tema": "introducao",
            "dificuldade": "iniciante",
            "ods": "ODS 9",
            "pontos": 10
        },

        "M01": {
            "titulo": "O que é a indústria espacial?",
            "tema": "industria espacial",
            "dificuldade": "iniciante",
            "ods": "ODS 9",
            "pontos": 20
        },
        "M02": {
            "titulo": "Como satélites impactam a vida na Terra",
            "tema": "satelites",
            "dificuldade": "iniciante",
            "ods": "ODS 9",
            "pontos": 20
        },
        "M03": {
            "titulo": "GPS e navegação por satélite",
            "tema": "satelites",
            "dificuldade": "iniciante",
            "ods": "ODS 11",
            "pontos": 20
        },
        "M04": {
            "titulo": "Internet via satélite e conectividade",
            "tema": "conectividade",
            "dificuldade": "iniciante",
            "ods": "ODS 9",
            "pontos": 25
        },
        "M05": {
            "titulo": "Observação da Terra por imagens orbitais",
            "tema": "dados espaciais",
            "dificuldade": "iniciante",
            "ods": "ODS 13",
            "pontos": 25
        },
        "M06": {
            "titulo": "Dados espaciais aplicados à agricultura",
            "tema": "agricultura",
            "dificuldade": "iniciante",
            "ods": "ODS 2",
            "pontos": 25
        },
        "M07": {
            "titulo": "Cidades inteligentes e dados orbitais",
            "tema": "cidades inteligentes",
            "dificuldade": "iniciante",
            "ods": "ODS 11",
            "pontos": 25
        },
        "M08": {
            "titulo": "Economia espacial e novos negócios",
            "tema": "economia espacial",
            "dificuldade": "iniciante",
            "ods": "ODS 8",
            "pontos": 30
        },
        "M09": {
            "titulo": "Profissões da economia espacial",
            "tema": "carreiras",
            "dificuldade": "iniciante",
            "ods": "ODS 8",
            "pontos": 30
        },
        "M10": {
            "titulo": "Introdução à inteligência artificial no espaço",
            "tema": "ia",
            "dificuldade": "iniciante",
            "ods": "ODS 9",
            "pontos": 30
        },

        "M11": {
            "titulo": "Como satélites coletam dados",
            "tema": "dados espaciais",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 40
        },
        "M12": {
            "titulo": "Sensoriamento remoto aplicado",
            "tema": "dados espaciais",
            "dificuldade": "intermediario",
            "ods": "ODS 13",
            "pontos": 40
        },
        "M13": {
            "titulo": "Índices de vegetação e agricultura sustentável",
            "tema": "agricultura",
            "dificuldade": "intermediario",
            "ods": "ODS 2",
            "pontos": 40
        },
        "M14": {
            "titulo": "Monitoramento de áreas urbanas por satélite",
            "tema": "cidades inteligentes",
            "dificuldade": "intermediario",
            "ods": "ODS 11",
            "pontos": 40
        },
        "M15": {
            "titulo": "IA para análise de imagens espaciais",
            "tema": "ia",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 45
        },
        "M16": {
            "titulo": "Automação e sistemas espaciais",
            "tema": "automacao",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 45
        },
        "M17": {
            "titulo": "Como dados espaciais ajudam decisões públicas",
            "tema": "dados espaciais",
            "dificuldade": "intermediario",
            "ods": "ODS 11",
            "pontos": 45
        },
        "M18": {
            "titulo": "Sustentabilidade e tecnologia orbital",
            "tema": "sustentabilidade",
            "dificuldade": "intermediario",
            "ods": "ODS 13",
            "pontos": 45
        },
        "M19": {
            "titulo": "Modelos de negócio baseados em satélites",
            "tema": "economia espacial",
            "dificuldade": "intermediario",
            "ods": "ODS 8",
            "pontos": 45
        },
        "M20": {
            "titulo": "Inclusão digital com conectividade espacial",
            "tema": "conectividade",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 45
        },

        "M21": {
            "titulo": "Projetando uma solução educacional espacial",
            "tema": "educacao",
            "dificuldade": "intermediario",
            "ods": "ODS 4",
            "pontos": 50
        },
        "M22": {
            "titulo": "Gamificação aplicada ao ensino de tecnologia",
            "tema": "educacao",
            "dificuldade": "intermediario",
            "ods": "ODS 4",
            "pontos": 50
        },
        "M23": {
            "titulo": "Análise de dados para recomendação de trilhas",
            "tema": "ia",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 50
        },
        "M24": {
            "titulo": "Dados espaciais e ação climática",
            "tema": "sustentabilidade",
            "dificuldade": "intermediario",
            "ods": "ODS 13",
            "pontos": 50
        },
        "M25": {
            "titulo": "Agricultura de precisão com apoio orbital",
            "tema": "agricultura",
            "dificuldade": "intermediario",
            "ods": "ODS 2",
            "pontos": 50
        },
        "M26": {
            "titulo": "Infraestrutura espacial e telecomunicações",
            "tema": "conectividade",
            "dificuldade": "intermediario",
            "ods": "ODS 9",
            "pontos": 50
        },
        "M27": {
            "titulo": "Sistemas autônomos em missões espaciais",
            "tema": "automacao",
            "dificuldade": "avancado",
            "ods": "ODS 9",
            "pontos": 60
        },
        "M28": {
            "titulo": "Inteligência artificial para tomada de decisão",
            "tema": "ia",
            "dificuldade": "avancado",
            "ods": "ODS 9",
            "pontos": 60
        },
        "M29": {
            "titulo": "Desafios éticos do uso de dados espaciais",
            "tema": "dados espaciais",
            "dificuldade": "avancado",
            "ods": "ODS 9",
            "pontos": 60
        },
        "M30": {
            "titulo": "Educação para carreiras da economia espacial",
            "tema": "carreiras",
            "dificuldade": "avancado",
            "ods": "ODS 8",
            "pontos": 60
        },
        "M31": {
            "titulo": "Criação de protótipos para Space Connect",
            "tema": "inovacao",
            "dificuldade": "avancado",
            "ods": "ODS 9",
            "pontos": 70
        },
        "M32": {
            "titulo": "Análise de impacto social da tecnologia espacial",
            "tema": "impacto social",
            "dificuldade": "avancado",
            "ods": "ODS 11",
            "pontos": 70
        },
        "M33": {
            "titulo": "Produto digital para economia espacial",
            "tema": "economia espacial",
            "dificuldade": "avancado",
            "ods": "ODS 8",
            "pontos": 70
        },
        "M34": {
            "titulo": "Pitch de inovação espacial",
            "tema": "inovacao",
            "dificuldade": "avancado",
            "ods": "ODS 8",
            "pontos": 70
        },
        "M35": {
            "titulo": "Projeto final StarLearn Academy",
            "tema": "projeto final",
            "dificuldade": "avancado",
            "ods": "ODS 9",
            "pontos": 100
        }
    }

    return missoes


def criar_grafo():
    """
    Cria um grafo direcionado representando a ordem recomendada das missões.
    Cada chave aponta para as próximas missões possíveis.
    """

    grafo = {
        "INICIO": ["M01", "M02", "M08"],

        "M01": ["M03", "M04", "M09"],
        "M02": ["M05", "M06", "M07"],
        "M03": ["M11", "M20"],
        "M04": ["M20", "M26"],
        "M05": ["M11", "M12"],
        "M06": ["M13", "M25"],
        "M07": ["M14", "M17"],
        "M08": ["M19", "M30"],
        "M09": ["M21", "M30"],
        "M10": ["M15", "M23"],

        "M11": ["M12", "M15"],
        "M12": ["M18", "M24"],
        "M13": ["M25", "M32"],
        "M14": ["M17", "M32"],
        "M15": ["M23", "M28"],
        "M16": ["M27"],
        "M17": ["M24", "M32"],
        "M18": ["M24", "M32"],
        "M19": ["M33", "M34"],
        "M20": ["M26", "M32"],

        "M21": ["M22", "M31"],
        "M22": ["M23", "M31"],
        "M23": ["M28", "M31"],
        "M24": ["M32", "M35"],
        "M25": ["M32", "M35"],
        "M26": ["M33", "M35"],
        "M27": ["M31", "M35"],
        "M28": ["M31", "M35"],
        "M29": ["M31", "M35"],
        "M30": ["M33", "M34"],

        "M31": ["M35"],
        "M32": ["M35"],
        "M33": ["M35"],
        "M34": ["M35"],
        "M35": []
    }

    return grafo


def listar_missoes(missoes):
    """
    Exibe todas as missões cadastradas.
    """

    print("\n=== MISSÕES DISPONÍVEIS NO STARLEARN ACADEMY ===")
    for codigo, dados in missoes.items():
        print(f"{codigo} - {dados['titulo']} | Tema: {dados['tema']} | Pontos: {dados['pontos']}")


def listar_temas(missoes):
    """
    Lista os temas existentes nas missões.
    """

    temas = sorted(set(dados["tema"] for dados in missoes.values()))

    print("\n=== TEMAS DISPONÍVEIS ===")
    for tema in temas:
        print(f"- {tema}")


def buscar_missoes_por_tema(missoes, tema):
    """
    Retorna as missões relacionadas a um tema escolhido pelo usuário.
    """

    encontradas = []

    for codigo, dados in missoes.items():
        if dados["tema"].lower() == tema.lower():
            encontradas.append(codigo)

    return encontradas


def bfs_menor_caminho(grafo, inicio, destino):
    """
    Usa fila para encontrar o menor caminho entre duas missões dentro do grafo.
    BFS = Busca em Largura.
    """

    fila = deque()
    fila.append([inicio])

    visitados = set()

    while fila:
        caminho = fila.popleft()
        atual = caminho[-1]

        if atual == destino:
            return caminho

        if atual not in visitados:
            visitados.add(atual)

            for vizinho in grafo.get(atual, []):
                novo_caminho = list(caminho)
                novo_caminho.append(vizinho)
                fila.append(novo_caminho)

    return None


def dfs_com_pilha(grafo, inicio):
    """
    Usa pilha para percorrer o grafo em profundidade.
    DFS = Busca em Profundidade.
    """

    pilha = [inicio]
    visitados = set()
    ordem = []

    while pilha:
        atual = pilha.pop()

        if atual not in visitados:
            visitados.add(atual)
            ordem.append(atual)

            for vizinho in reversed(grafo.get(atual, [])):
                if vizinho not in visitados:
                    pilha.append(vizinho)

    return ordem


def calcular_pontuacao_rota(missoes, rota):
    """
    Calcula a pontuação total de uma rota de aprendizagem.
    """

    total = 0

    for codigo in rota:
        total += missoes[codigo]["pontos"]

    return total


def recomendar_rota_por_tema(missoes, grafo, tema):
    """
    Recomenda a melhor rota até uma missão relacionada ao tema escolhido.
    A lógica usa BFS para encontrar o menor caminho até cada missão do tema.
    Depois, escolhe a rota com melhor equilíbrio entre tamanho e pontuação.
    """

    destinos = buscar_missoes_por_tema(missoes, tema)

    if not destinos:
        return None

    melhor_rota = None
    melhor_score = -1

    for destino in destinos:
        rota = bfs_menor_caminho(grafo, "INICIO", destino)

        if rota:
            pontuacao = calcular_pontuacao_rota(missoes, rota)
            tamanho = len(rota)

            # Quanto maior a pontuação e menor o caminho, melhor a recomendação
            score = pontuacao / tamanho

            if score > melhor_score:
                melhor_score = score
                melhor_rota = rota

    return melhor_rota


def exibir_rota(missoes, rota):
    """
    Exibe a rota recomendada com detalhes.
    """

    if not rota:
        print("\nNão foi possível encontrar uma rota para esse tema.")
        return

    print("\n=== ROTA RECOMENDADA ===")

    for posicao, codigo in enumerate(rota, start=1):
        dados = missoes[codigo]
        print(f"{posicao}. {codigo} - {dados['titulo']}")
        print(f"   Tema: {dados['tema']}")
        print(f"   Dificuldade: {dados['dificuldade']}")
        print(f"   ODS: {dados['ods']}")
        print(f"   Pontos: {dados['pontos']}")

    total = calcular_pontuacao_rota(missoes, rota)
    print(f"\nPontuação total estimada da rota: {total} pontos")


def analisar_nivel_rota(missoes, rota):
    """
    Analisa a rota e informa o nível predominante da jornada recomendada.
    """

    if not rota:
        return "Sem rota para análise."

    contagem = {
        "iniciante": 0,
        "intermediario": 0,
        "avancado": 0
    }

    for codigo in rota:
        dificuldade = missoes[codigo]["dificuldade"]
        contagem[dificuldade] += 1

    nivel_predominante = max(contagem, key=contagem.get)

    if nivel_predominante == "iniciante":
        return "Rota indicada para quem está começando na indústria espacial."
    elif nivel_predominante == "intermediario":
        return "Rota indicada para quem já possui alguma base sobre tecnologia espacial."
    else:
        return "Rota avançada, indicada para usuários que desejam aprofundar conhecimentos."


def simular_fila_de_estudos(missoes, rota):
    """
    Simula uma fila de estudos.
    O primeiro conteúdo que entra é o primeiro a ser estudado.
    """

    if not rota:
        print("\nNão há rota para simular fila de estudos.")
        return

    fila_estudos = deque(rota)

    print("\n=== SIMULAÇÃO DA FILA DE ESTUDOS ===")

    while fila_estudos:
        codigo = fila_estudos.popleft()
        print(f"Estudando agora: {codigo} - {missoes[codigo]['titulo']}")

    print("Fila de estudos finalizada.")


def simular_pilha_de_revisao(missoes, rota):
    """
    Simula uma pilha de revisão.
    A última missão estudada será a primeira a ser revisada.
    """

    if not rota:
        print("\nNão há rota para simular pilha de revisão.")
        return

    pilha_revisao = list(rota)

    print("\n=== SIMULAÇÃO DA PILHA DE REVISÃO ===")

    while pilha_revisao:
        codigo = pilha_revisao.pop()
        print(f"Revisando: {codigo} - {missoes[codigo]['titulo']}")

    print("Pilha de revisão finalizada.")


def menu():
    """
    Menu principal da aplicação.
    """

    missoes = criar_missoes()
    grafo = criar_grafo()
    rota_atual = None

    while True:
        print("\n==========================================")
        print(" STARLEARN ACADEMY - TRILHAS DE APRENDIZAGEM ESPACIAL")
        print("==========================================")
        print("1 - Listar todas as missões")
        print("2 - Listar temas disponíveis")
        print("3 - Recomendar rota por tema")
        print("4 - Simular fila de estudos")
        print("5 - Simular pilha de revisão")
        print("6 - Percorrer grafo com pilha DFS")
        print("7 - Buscar menor caminho até uma missão")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            listar_missoes(missoes)

        elif opcao == "2":
            listar_temas(missoes)

        elif opcao == "3":
            listar_temas(missoes)
            tema = input("\nDigite o tema desejado: ")

            rota_atual = recomendar_rota_por_tema(missoes, grafo, tema)

            exibir_rota(missoes, rota_atual)
            print("\nAnálise da rota:")
            print(analisar_nivel_rota(missoes, rota_atual))

        elif opcao == "4":
            simular_fila_de_estudos(missoes, rota_atual)

        elif opcao == "5":
            simular_pilha_de_revisao(missoes, rota_atual)

        elif opcao == "6":
            ordem = dfs_com_pilha(grafo, "INICIO")

            print("\n=== PERCURSO DO GRAFO COM PILHA DFS ===")
            for codigo in ordem:
                print(f"{codigo} - {missoes[codigo]['titulo']}")

        elif opcao == "7":
            listar_missoes(missoes)
            destino = input("\nDigite o código da missão de destino. Exemplo: M35: ").upper()

            if destino not in missoes:
                print("Código de missão inválido.")
            else:
                caminho = bfs_menor_caminho(grafo, "INICIO", destino)
                exibir_rota(missoes, caminho)

        elif opcao == "0":
            print("\nEncerrando o sistema StarLearn Academy.")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()