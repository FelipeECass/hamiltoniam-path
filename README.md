# Caminho Hamiltoniano — Projeto em Python

## Descrição do Projeto

Este projeto implementa um algoritmo para **encontrar um Caminho Hamiltoniano** em um grafo **dirigido ou não dirigido**.  
Um **Caminho Hamiltoniano** é uma sequência de vértices onde **cada vértice é visitado exatamente uma vez**.  
O problema é clássico na Teoria dos Grafos e tem relação direta com o **Problema do Caixeiro Viajante (TSP)**.

O código utiliza **duas abordagens**:
1. **Programação Dinâmica com Bitmasking** (eficiente para até ~20 vértices)
2. **Backtracking com poda heurística** (funciona para grafos maiores, embora exponencial)

---

## Explicação do Código (linha a linha — visão geral)

### Estrutura principal
- `class Graph:`  
  Define a estrutura do grafo, armazenando o número de vértices, se é dirigido e suas arestas (lista de adjacência e matriz de adjacência).

- `add_edge(u, v)`  
  Adiciona uma aresta entre os vértices `u` e `v`. Se o grafo for não dirigido, adiciona nas duas direções.

- `from_edge_list(...)`  
  Cria o grafo a partir de uma lista de arestas.

### Algoritmo Bitmask DP (`hamiltonian_path_bitmask`)
- Usa **máscaras de bits** para representar subconjuntos de vértices visitados.  
- `dp[mask][v]` armazena o **último vértice visitado** em um caminho que cobre o conjunto `mask`.  
- A cada passo, tenta adicionar um novo vértice `u` não visitado, se houver aresta `v → u`.  
- Quando `mask == FULL` (todos os vértices visitados), o caminho é reconstruído.

Complexidade aproximada: **O(n² × 2ⁿ)**

### Algoritmo Backtracking (`hamiltonian_path_backtracking`)
- Usa **DFS recursiva**, tentando construir caminhos passo a passo.  
- Marca vértices como visitados e faz chamadas recursivas para os vizinhos não visitados.  
- Se o caminho tiver `n` vértices, encontrou um Caminho Hamiltoniano.  
- Inclui **heurísticas**:
  - Escolher vértices de partida com maior grau.
  - Explorar vizinhos com menos opções primeiro (ordenação heurística).

Complexidade no pior caso: **O(n!)**

### Interface de Linha de Comando
- Argumentos:
  - `--n`: número de vértices  
  - `--edges`: lista de arestas no formato `"u v,u v,..."`
  - `--directed`: indica grafo dirigido
  - `--method`: `bitmask`, `backtrack` ou `auto`

Exemplo:
```bash
python hamiltonian_path.py --n 6 --edges "0 1,0 3,1 2,1 3,1 4,2 4,3 4,3 5,4 5"
```

Saída:
```
Hamiltonian path encontrada:
2 1 0 3 4 5
```

---

## ⚙️ Como Executar o Projeto

### 1. Requisitos
- Python 3.8+
- Nenhuma dependência externa

### 2. Clonar o repositório
```bash
git clone https://github.com/seu-usuario/hamiltonian-path.git
cd hamiltonian-path
```

### 3. Executar o código
```bash
python hamiltonian_path.py --n 6 --edges "0 1,0 3,1 2,1 3,1 4,2 4,3 4,3 5,4 5"
```

### 4. Exemplo com grafo dirigido
```bash
python hamiltonian_path.py --n 4 --edges "0 1,1 2,2 3" --directed
```

---

## Relatório Técnico

### 1. Classes de Complexidade

| Classe | Definição | Exemplo |
|--------|------------|----------|
| **P** | Problemas resolvíveis em tempo polinomial. | Busca em largura (BFS), Dijkstra |
| **NP** | Problemas cujas soluções podem ser **verificadas** em tempo polinomial. | Caminho Hamiltoniano |
| **NP-Completo** | Problemas em NP tão difíceis quanto qualquer outro em NP. | Caminho Hamiltoniano, Caixeiro Viajante |
| **NP-Difícil** | Problemas pelo menos tão difíceis quanto os NP-Completos, mas podem nem estar em NP. | Otimização do Caixeiro Viajante |

➡ O **Caminho Hamiltoniano** pertence à classe **NP-Completo**, pois:
- Está em NP (um caminho pode ser verificado rapidamente).
- É tão difícil quanto o **Problema do Caixeiro Viajante**, cuja decisão (existe caminho ≤ custo k?) é equivalente a perguntar se há um Caminho Hamiltoniano.

---

### 2. Complexidade Assintótica de Tempo

#### a) Programação Dinâmica (bitmask)
- Cada subconjunto de vértices (`2ⁿ`) é processado para cada vértice (`n`).
- Para cada estado, podem ser testadas até `n` transições.  
**⇒ T(n) = O(n² × 2ⁿ)**

#### b) Backtracking
- Explora todas as permutações possíveis de vértices.  
**⇒ T(n) = O(n!)**

---

### 3. Aplicação do Teorema Mestre

O **Teorema Mestre** se aplica a **recorrências do tipo divide-and-conquer** (ex: `T(n) = aT(n/b) + f(n)`).  
Nos algoritmos de Caminho Hamiltoniano:
- Não há divisão sistemática do problema em subproblemas menores com fator fixo.
- O algoritmo é **combinatorial** e **exponencial** (não recursão balanceada).  
➡ Portanto, **não é possível aplicar o Teorema Mestre** neste caso.

---

### 4. Análise dos Casos de Complexidade

| Caso | Descrição | Complexidade | Comentário |
|------|------------|---------------|-------------|
| **Melhor caso** | O caminho Hamiltoniano é encontrado rapidamente (ex: grafo completo). | O(n) ou O(n²) | Muitas opções viáveis. |
| **Caso médio** | Algumas tentativas falham, mas o caminho é encontrado. | O(n² × 2ⁿ) ou O(k × n!) | Depende da densidade do grafo. |
| **Pior caso** | Nenhum caminho Hamiltoniano existe (explora todas as possibilidades). | O(n!) | Grafos esparsos e desconexos. |

➡ Em grafos grandes, o algoritmo pode se tornar inviável, refletindo a natureza **NP-Completa** do problema.

---

### Referências

- T. H. Cormen et al. *Introduction to Algorithms*, 3rd Ed.  
- AULA 02 — Introdução à teoria da complexidade.  
- [GitHub: joaopauloaramuni/fundamentos-de-projeto-e-analise-de-algoritmos](https://github.com/joaopauloaramuni/fundamentos-de-projeto-e-analise-de-algoritmos/tree/main/PDF)

