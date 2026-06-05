# 🚀 StarLearn Academy — Dynamic Programming

## 🌌 Global Solution FIAP — Space Connect

O **StarLearn Academy** é uma solução educacional gamificada criada para aproximar estudantes e usuários interessados do universo da **indústria espacial**, **tecnologias orbitais**, **dados espaciais**, **inteligência artificial** e **carreiras da economia espacial**.

Este repositório apresenta a entrega da disciplina de **Dynamic Programming**, utilizando estruturas de dados como **grafos**, **filas** e **pilhas** para representar e organizar uma jornada de aprendizagem dentro da plataforma **StarLearn Academy**.

---

## 📚 Índice

1. [Sobre o Projeto](#-sobre-o-projeto)
2. [Problema Abordado](#-problema-abordado)
3. [Solução Proposta](#-solução-proposta)
4. [Estruturas de Dados Utilizadas](#-estruturas-de-dados-utilizadas)
5. [Como a Lógica Funciona](#-como-a-lógica-funciona)
6. [Funcionalidades do Sistema](#-funcionalidades-do-sistema)
7. [Quantidade de Informações Utilizadas](#-quantidade-de-informações-utilizadas)
8. [Tecnologias Utilizadas](#-tecnologias-utilizadas)
9. [Como Executar o Projeto](#-como-executar-o-projeto)
10. [Exemplo de Uso](#-exemplo-de-uso)
11. [Estrutura do Código](#-estrutura-do-código)
12. [Relação com o Tema Space Connect](#-relação-com-o-tema-space-connect)
13. [Diferenciais do Projeto](#-diferenciais-do-projeto)
14. [Integrantes](#-integrantes)

---

# 🛰️ Sobre o Projeto

O projeto **StarLearn Academy** foi desenvolvido no contexto da Global Solution **Space Connect**, cujo tema envolve a indústria espacial, seus desafios, impactos e oportunidades.

A proposta geral do StarLearn Academy é criar uma plataforma educacional gamificada capaz de ensinar temas ligados à economia espacial de forma acessível, prática e interativa.

Na entrega de **Dynamic Programming**, o projeto foi representado por meio de um sistema em Python que organiza missões educacionais em uma estrutura de **grafo**. A partir dessa estrutura, o sistema consegue recomendar uma rota de aprendizagem para o usuário, simular uma fila de estudos e organizar uma pilha de revisão.

---

# 🎯 Problema Abordado

O problema identificado é a falta de acesso a uma educação prática, organizada e interativa sobre **indústria espacial**, **tecnologias orbitais**, **dados espaciais** e **carreiras da economia espacial**.

Muitos estudantes e usuários interessados em tecnologia ainda enxergam o espaço como um tema distante, associado apenas a foguetes, astronautas e planetas. No entanto, a indústria espacial está presente em diversas áreas da vida na Terra, como:

- 🛰️ satélites;
- 📍 GPS;
- 📡 telecomunicações;
- 🌐 internet via satélite;
- 🤖 inteligência artificial;
- 🌎 observação da Terra;
- 🌱 agricultura sustentável;
- 🏙️ cidades inteligentes;
- 🌦️ dados climáticos;
- ♻️ sustentabilidade;
- 💼 novos modelos de negócio;
- 👩‍🚀 carreiras tecnológicas.

Dessa forma, existe uma oportunidade de tornar esse conhecimento mais acessível, estruturado e motivador por meio de uma plataforma educacional.

---

# 💡 Solução Proposta

A solução proposta é o **StarLearn Academy**, uma plataforma educacional gamificada que organiza conteúdos sobre indústria espacial em **trilhas** e **missões**.

Neste projeto em Python, o StarLearn Academy utiliza estruturas de dados para representar a jornada de aprendizagem do usuário.

O sistema permite:

- ✅ cadastrar mais de 30 missões educacionais;
- ✅ organizar essas missões em um grafo;
- ✅ recomendar uma rota de aprendizagem conforme o tema de interesse do usuário;
- ✅ calcular a pontuação total da rota recomendada;
- ✅ analisar o nível predominante da jornada;
- ✅ simular uma fila de estudos;
- ✅ simular uma pilha de revisão;
- ✅ percorrer o grafo usando busca em profundidade;
- ✅ encontrar o menor caminho até uma missão usando busca em largura.

---

# 🧠 Estruturas de Dados Utilizadas

## 🕸️ Grafo

O grafo representa a relação entre as missões educacionais do StarLearn Academy.

Cada nó do grafo representa uma missão, e cada aresta representa uma conexão ou caminho possível entre conteúdos.

Exemplo:

```python
"INICIO": ["M01", "M02", "M08"]
```

Isso significa que, a partir do ponto inicial da plataforma, o usuário pode seguir para as missões **M01**, **M02** ou **M08**.

O grafo é importante porque permite representar uma jornada de aprendizagem com múltiplos caminhos possíveis, respeitando a lógica de progressão dos conteúdos.

---

## 🚶‍♂️ Fila

A fila é utilizada para simular a ordem recomendada de estudos.

No projeto, a fila segue o conceito **FIFO** — _First In, First Out_. Ou seja, o primeiro conteúdo inserido na fila será o primeiro a ser estudado.

A fila é utilizada em dois momentos principais:

1. Na busca em largura, para encontrar o menor caminho até uma missão.
2. Na simulação da fila de estudos, para mostrar a sequência recomendada de aprendizagem.

Exemplo de uso:

```python
fila_estudos = deque(rota)
```

---

## 🔁 Pilha

A pilha é utilizada para simular a ordem de revisão dos conteúdos.

No projeto, a pilha segue o conceito **LIFO** — _Last In, First Out_. Ou seja, o último conteúdo estudado será o primeiro a ser revisado.

Isso faz sentido em uma jornada educacional, pois conteúdos mais recentes geralmente são revisados primeiro para reforçar a memória do usuário.

Exemplo de uso:

```python
pilha_revisao = list(rota)
```

---

# ⚙️ Como a Lógica Funciona

O sistema funciona a partir de três componentes principais:

1. **Base de missões educacionais**
2. **Grafo de conexões entre missões**
3. **Funções de recomendação, busca e simulação**

Primeiro, o sistema cria um conjunto com mais de 30 missões relacionadas à indústria espacial. Cada missão possui informações como:

- código;
- título;
- tema;
- dificuldade;
- ODS relacionada;
- pontuação.

Depois, o sistema cria um grafo que conecta essas missões em uma ordem lógica de aprendizagem.

Quando o usuário escolhe um tema de interesse, o sistema busca missões relacionadas a esse tema e utiliza **busca em largura** para encontrar caminhos possíveis a partir do ponto inicial.

Em seguida, o sistema calcula a pontuação de cada rota encontrada e seleciona a rota mais interessante com base no equilíbrio entre pontuação e tamanho do caminho.

Após recomendar uma rota, o usuário pode simular:

- a fila de estudos;
- a pilha de revisão;
- o percurso completo do grafo;
- o menor caminho até uma missão específica.

---

# 🧩 Funcionalidades do Sistema

O sistema apresenta um menu interativo com as seguintes opções:

## 📋 1. Listar todas as missões

Exibe todas as missões cadastradas no StarLearn Academy, mostrando código, título, tema e pontuação.

## 🗂️ 2. Listar temas disponíveis

Mostra todos os temas disponíveis nas missões, como:

- indústria espacial;
- satélites;
- conectividade;
- dados espaciais;
- agricultura;
- cidades inteligentes;
- economia espacial;
- carreiras;
- inteligência artificial;
- sustentabilidade;
- inovação.

## 🧭 3. Recomendar rota por tema

Permite que o usuário escolha um tema de interesse. O sistema utiliza o grafo para recomendar uma rota de aprendizagem relacionada ao tema selecionado.

## 📚 4. Simular fila de estudos

Após a recomendação de uma rota, o sistema cria uma fila com as missões e simula a ordem em que o usuário deve estudar os conteúdos.

## 🔄 5. Simular pilha de revisão

Após a recomendação de uma rota, o sistema cria uma pilha com as missões e simula a ordem de revisão, começando pela última missão estudada.

## 🕸️ 6. Percorrer grafo com pilha DFS

Executa um percurso em profundidade no grafo utilizando pilha, demonstrando a aplicação da estrutura LIFO.

## 🎯 7. Buscar menor caminho até uma missão

Permite ao usuário informar o código de uma missão. O sistema utiliza busca em largura para encontrar o menor caminho entre o início da jornada e a missão escolhida.

---

# 🔢 Quantidade de Informações Utilizadas

O projeto atende ao requisito de conter **mais de 30 informações**, pois possui **36 nós/missões** no grafo:

- `INICIO`
- `M01`
- `M02`
- `M03`
- `M04`
- `M05`
- `M06`
- `M07`
- `M08`
- `M09`
- `M10`
- `M11`
- `M12`
- `M13`
- `M14`
- `M15`
- `M16`
- `M17`
- `M18`
- `M19`
- `M20`
- `M21`
- `M22`
- `M23`
- `M24`
- `M25`
- `M26`
- `M27`
- `M28`
- `M29`
- `M30`
- `M31`
- `M32`
- `M33`
- `M34`
- `M35`

Cada missão possui informações adicionais, como título, tema, dificuldade, ODS relacionada e pontuação.

Portanto, além de possuir mais de 30 nós, o projeto também possui um volume maior de dados considerando os atributos de cada missão.

---

# 🛠️ Tecnologias Utilizadas

- 🐍 Python 3
- 📦 Estrutura `dict`
- 📃 Estrutura `list`
- 🚶 Estrutura `deque`
- 🕸️ Grafo direcionado
- 🔍 Busca em largura — BFS
- 🔎 Busca em profundidade — DFS
- 🚶‍♂️ Fila
- 🔁 Pilha
- 🧩 Funções com `def`

---

# ▶️ Como Executar o Projeto

## ✅ Pré-requisitos

Para executar o projeto, é necessário ter o Python instalado na máquina.

Versão recomendada:

```bash
Python 3.10 ou superior
```

## 📥 Passo 1 — Clonar o repositório

```bash
git clone https://github.com/pedrofaleirosss/star-learn-academy-python.git
```

## 📁 Passo 2 — Acessar a pasta do projeto

```bash
cd star-learn-academy-python
```

## 🚀 Passo 3 — Executar o arquivo Python

```bash
python starlearn.py
```

Caso esteja usando Linux ou Mac, pode ser necessário utilizar:

```bash
python3 starlearn.py
```

---

# 🧪 Exemplo de Uso

Ao executar o sistema, será exibido o seguinte menu:

```text
==========================================
 STARLEARN ACADEMY - TRILHAS DE APRENDIZAGEM ESPACIAL
==========================================
1 - Listar todas as missões
2 - Listar temas disponíveis
3 - Recomendar rota por tema
4 - Simular fila de estudos
5 - Simular pilha de revisão
6 - Percorrer grafo com pilha DFS
7 - Buscar menor caminho até uma missão
0 - Sair
```

Exemplo de fluxo:

1. O usuário escolhe a opção `2` para listar os temas disponíveis.
2. Depois escolhe a opção `3` para recomendar uma rota.
3. Digita o tema `ia`.
4. O sistema recomenda uma rota de aprendizagem relacionada à inteligência artificial.
5. Em seguida, o usuário pode escolher a opção `4` para simular a fila de estudos.
6. Também pode escolher a opção `5` para simular a pilha de revisão.

---

# 🧱 Estrutura do Código

O projeto foi desenvolvido em um único arquivo Python, contendo as seguintes funções principais:

## `criar_missoes()`

Cria a base de missões educacionais do StarLearn Academy.

## `criar_grafo()`

Cria o grafo direcionado que representa as conexões entre as missões.

## `listar_missoes()`

Exibe todas as missões cadastradas.

## `listar_temas()`

Lista os temas disponíveis na base de missões.

## `buscar_missoes_por_tema()`

Busca missões relacionadas a um tema informado pelo usuário.

## `bfs_menor_caminho()`

Utiliza fila para encontrar o menor caminho entre o início da jornada e uma missão de destino.

## `dfs_com_pilha()`

Utiliza pilha para percorrer o grafo em profundidade.

## `calcular_pontuacao_rota()`

Calcula a pontuação total de uma rota de aprendizagem.

## `recomendar_rota_por_tema()`

Recomenda uma rota de aprendizagem com base no tema escolhido pelo usuário.

## `exibir_rota()`

Exibe a rota recomendada com detalhes das missões.

## `analisar_nivel_rota()`

Analisa a dificuldade predominante da rota recomendada.

## `simular_fila_de_estudos()`

Simula a ordem de estudos utilizando uma fila.

## `simular_pilha_de_revisao()`

Simula a ordem de revisão utilizando uma pilha.

## `menu()`

Controla a execução principal do sistema.

---

# 🌍 Relação com o Tema Space Connect

O projeto está diretamente relacionado ao tema **Space Connect**, pois utiliza a educação como forma de aproximar estudantes e usuários interessados da indústria espacial.

A solução **StarLearn Academy** conecta conhecimento espacial a problemas e oportunidades reais na Terra, mostrando como tecnologias orbitais podem ser aplicadas em áreas como:

- 📡 conectividade;
- 🤖 inteligência artificial;
- 🛰️ dados espaciais;
- 🌱 agricultura sustentável;
- 🏙️ cidades inteligentes;
- ♻️ sustentabilidade;
- 💼 economia espacial;
- 👩‍🚀 carreiras tecnológicas.

A proposta também se conecta às ODS indicadas no desafio:

| ODS       | Relação com o projeto                                                     |
| --------- | ------------------------------------------------------------------------- |
| 🌾 ODS 2  | Conteúdos sobre agricultura sustentável e uso de dados espaciais no campo |
| 💼 ODS 8  | Formação para carreiras da economia espacial                              |
| 🏗️ ODS 9  | Educação em inovação, indústria e infraestrutura espacial                 |
| 🏙️ ODS 11 | Aplicações de dados orbitais em cidades inteligentes                      |
| 🌎 ODS 13 | Educação sobre ação climática e dados ambientais                          |

Dessa forma, o StarLearn Academy transforma o tema espacial em uma experiência educacional prática, tecnológica e aplicável à realidade.

---

# ✨ Diferenciais do Projeto

O diferencial do StarLearn Academy nesta implementação é o uso de estruturas de dados para representar uma jornada educacional.

Em vez de apenas listar conteúdos, o sistema:

- 🕸️ organiza missões em uma rede de aprendizagem;
- 🧭 recomenda caminhos personalizados;
- 📌 usa grafo para representar relações entre conteúdos;
- 🚶‍♂️ usa fila para planejar a ordem de estudos;
- 🔁 usa pilha para organizar revisões;
- ⭐ calcula pontuação;
- 📊 analisa nível da rota;
- 👤 permite interação direta com o usuário.

Isso demonstra como conceitos de Dynamic Programming e estruturas de dados podem ser aplicados em uma solução real dentro do contexto da Global Solution.

---

# 👥 Integrantes

| Nome                   | RM     |
| ---------------------- | ------ |
| Pedro Alves Faleiros   | 562523 |
| Luan Shiba Felix       | 565541 |
| João Pedro Morra Lopes | 565737 |

---

# 📌 Status do Projeto

Projeto desenvolvido para fins acadêmicos na Global Solution da FIAP.

**Solução:** StarLearn Academy  
**Tema:** Space Connect  
**Disciplina:** Dynamic Programming  
**Linguagem:** Python 🐍

---

# 🚀 StarLearn Academy

> Educação em órbita para formar mentes do futuro.
