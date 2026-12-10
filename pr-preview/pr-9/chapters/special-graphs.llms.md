# Special Graphs and Representations

Code

Complete, cycle and bipartite graphs, subgraphs, and adjacency lists and matrices

Published

Last modified: 2026-12-09 16:14:33 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on graphs:
>
> - complete graphs $K_n$, cycle graphs $C_n$, bipartite graphs and subgraphs;
> - adjacency lists and adjacency matrices, with parallel edges counted in the matrix, and when a list takes less space than a matrix.
>
> The examples and the exercises are new.

# 1 Special graphs and subgraphs

> **NOTE:**
>
> **Exercise 1 (A chess tournament)** A chess club has 8 members, and every two members play each other exactly once. How many games are played?

> **NOTE:**
>
> *Solution 1*. Draw a vertex for each member and an edge for each game. Each member plays the 7 others, so each vertex has degree 7 ([Definition: Degree](../chapters/graphs.llms.md#def-degree)). By [Theorem: The handshake theorem](../chapters/graphs.llms.md#thm-handshake), $2 {\mathopen{}\left|E\right|\mathclose{}} = 8 \cdot 7 = 56$, so there are ${\mathopen{}\left|E\right|\mathclose{}} = 28$ games.

> **NOTE:**
>
> **Definition 1 (Complete graph)** For a positive integer $n$, a **[complete graph](https://en.wiktionary.org/wiki/complete_graph)** $K_n$ ([Wikipedia contributors 2026d](#ref-wikipedia_complete_graph)) is a simple graph ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)) with $n$ vertices in which every two different vertices are adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)). Two complete graphs with $n$ vertices differ only in the names of their vertices, so we write $K_n$ for any of them.

> **NOTE:**
>
> **Example 1 (The tournament graph)** The graph of [Solution 1](#sol-round-robin), with a vertex for each member and an edge for each game, is a complete graph on 8 vertices, $K_8$ ([Definition 1](#def-complete-graph)).

> **NOTE:**
>
> **Definition 2 (Cycle graph)** For an integer $n \ge 3$, a **[cycle](https://en.wiktionary.org/wiki/cycle) [graph](https://en.wiktionary.org/wiki/graph)** $C_n$ ([Wikipedia contributors 2026e](#ref-wikipedia_cycle_graph)) is a simple graph ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)) with vertices $v_1, \ldots, v_n$ and the $n$ edges
>
> $${\mathopen{}\left\{v_1, v_2\right\}\mathclose{}}, {\mathopen{}\left\{v_2, v_3\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{v_{n - 1}, v_n\right\}\mathclose{}}, {\mathopen{}\left\{v_n, v_1\right\}\mathclose{}}.$$
>
> Going along these edges in order from $v_1$ visits every vertex and returns to $v_1$. Two cycle graphs with $n$ vertices differ only in the names of their vertices, so we write $C_n$ for any of them.

> **NOTE:**
>
> **Example 2 (A round table)** Nine people sit around a round table. The graph with a vertex for each person, and an edge between each two people who sit next to each other, is a cycle graph on 9 vertices, $C_9$ ([Definition 2](#def-cycle-graph)): going around the table visits each person once, and each person sits next to exactly two others.

> **NOTE:**
>
> **Definition 3 (Bipartite graph)** A graph $G = (V, E)$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is **bipartite** ([Wikipedia contributors 2026c](#ref-wikipedia_bipartite_graph)) if there are two sets $V_1$ and $V_2$ with $V_1 \cup V_2 = V$ and $V_1 \cap V_2 = \emptyset$ ([Definition: Union](https://morrison-lab.github.io/mcs/chapters/sets.html#def-union), [Definition: Intersection](https://morrison-lab.github.io/mcs/chapters/sets.html#def-intersection)), such that every edge has one endpoint in $V_1$ and the other endpoint in $V_2$.

> **NOTE:**
>
> **Example 3 (The cube graph is bipartite)** Let $Q_3$ be the graph whose vertices are the eight bit strings of length 3, with an edge between two strings when they differ in exactly one position ([Wikipedia contributors 2026f](#ref-wikipedia_hypercube_graph)). For example, $000$ and $010$ are adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)), but $000$ and $011$ are not. [Figure 1](#fig-cube) draws $Q_3$ as the corners and edges of a cube.
>
> Let $V_1$ be the strings with an even number of ones, and $V_2$ the strings with an odd number of ones:
>
> $$V_1 = {\mathopen{}\left\{000, 011, 101, 110\right\}\mathclose{}}, \qquad V_2 = {\mathopen{}\left\{001, 010, 100, 111\right\}\mathclose{}}.$$
>
> Changing one position of a string changes its number of ones by exactly one, from even to odd or from odd to even. So every edge has one endpoint in $V_1$ and the other in $V_2$, and $Q_3$ is bipartite ([Definition 3](#def-bipartite)).
>
> [![Eight circles labeled with the bit strings of length 3, drawn as an outer square 000, 100, 110, 010 and an inner square 001, 101, 111, 011, with each outer corner joined to the inner corner whose label differs in the last position. Lines join exactly the strings that differ in one position. The strings 000, 011, 101 and 110 are shaded gray, and every line joins a shaded circle to an unshaded one.](../images/graphs-cube.png)](../images/graphs-cube.png "Figure 1: The cube graph Q_3, with the strings in V_1 shaded.")
>
> Figure 1: The cube graph $Q_3$, with the strings in $V_1$ shaded.

> **NOTE:**
>
> **Definition 4 (Subgraph)** A **[subgraph](https://en.wiktionary.org/wiki/subgraph)** of a graph $G = (V, E)$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is a graph $H = (W, F)$ with $W \subseteq V$ and $F \subseteq E$ ([Definition: Subset](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset)), where each edge of $F$ has the same endpoints in $H$ as in $G$. Since $H$ is a graph, the endpoints of each edge of $F$ are in $W$.

> **NOTE:**
>
> **Example 4 (Leaving out a computer)** Take the computer $b$ out of the office ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)), with its cables ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$ and ${\mathopen{}\left\{b, d\right\}\mathclose{}}$. What is left is a subgraph ([Definition 4](#def-subgraph)) of the office graph, with vertex set ${\mathopen{}\left\{a, c, d, e, f\right\}\mathclose{}}$ and the five edges
>
> $${\mathopen{}\left\{a, c\right\}\mathclose{}}, {\mathopen{}\left\{c, e\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{d, f\right\}\mathclose{}}, {\mathopen{}\left\{e, f\right\}\mathclose{}}.$$
>
> Taking out $b$ but keeping the edge ${\mathopen{}\left\{b, d\right\}\mathclose{}}$ would not give a subgraph, since one endpoint of that edge would not be a vertex.

# 2 Representing graphs

> **NOTE:**
>
> **Exercise 2 (Storing the office graph)** A program can store the office graph ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)) in either of two ways:
>
> - for each vertex, a list of its neighbors ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent));
> - a table with a row and a column for each vertex, and a 1 or a 0 in each of its cells, for “adjacent” or “not adjacent”.
>
> Which way stores fewer entries?

> **NOTE:**
>
> *Solution 2*. The lists of neighbors. The list of $v$ has $\deg(v)$ entries ([Definition: Degree](../chapters/graphs.llms.md#def-degree)), since the office graph is simple ([Example: Simple or not](../chapters/graphs.llms.md#exm-simple-graph)), so the lists have $16$ entries in all, by [Solution](../chapters/graphs.llms.md#sol-degree-sum). The table has $6 \cdot 6 = 36$ cells.

> **NOTE:**
>
> **Definition 5 (Adjacency list)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)). An **[adjacency list](https://en.wiktionary.org/wiki/adjacency_list)** of $G$ ([Wikipedia contributors 2026a](#ref-wikipedia_adjacency_list)) lists, for each vertex $v$,
>
> - if $G$ is a graph, the neighbors of $v$ ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent));
> - if $G$ is a directed graph, the vertices $u$ with an edge $(v, u)$ from $v$ to $u$.

> **NOTE:**
>
> **Example 5 (Two adjacency lists)** The adjacency list ([Definition 5](#def-adjacency-list)) of the office graph ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)), on the left, and of the web pages ([Example: Links between web pages](../chapters/graphs.llms.md#exm-web-links)), on the right, are
>
> | Vertex | Neighbors |
> |:------:|:---------:|
> |  $a$   |  $b, c$   |
> |  $b$   | $a, c, d$ |
> |  $c$   | $a, b, e$ |
> |  $d$   | $b, e, f$ |
> |  $e$   | $c, d, f$ |
> |  $f$   |  $d, e$   |
>
> |  Page   |      Links to       |
> |:-------:|:-------------------:|
> |  home   |     about, blog     |
> |  about  |       contact       |
> |  blog   | home, blog, contact |
> | contact |        home         |
>
> In the office graph, each edge ${\mathopen{}\left\{u, v\right\}\mathclose{}}$ appears twice: $v$ is in the list of $u$, and $u$ is in the list of $v$. In the web graph, each edge appears once, in the list of the page where it starts.

> **NOTE:**
>
> **Definition 6 (Adjacency matrix)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)), and list its vertices in a chosen order as $v_1, \ldots, v_n$. The **[adjacency matrix](https://en.wiktionary.org/wiki/adjacency_matrix)** of $G$ ([Wikipedia contributors 2026b](#ref-wikipedia_adjacency_matrix)) is the $n \times n$ matrix ([Definition: Matrix](https://morrison-lab.github.io/mds/linear-algebra-matrices.html#def-matrix)) $A_G$ whose entry $a_{ij}$ in row $i$ and column $j$ is
>
> - if $G$ is a graph, the number of edges with endpoints $v_i$ and $v_j$;
> - if $G$ is a directed graph, the number of edges from $v_i$ to $v_j$.
>
> So a loop at $v_i$ adds 1 to the diagonal entry $a_{ii}$.

> **NOTE:**
>
> **Example 6 (The adjacency matrix of the office graph)** With its vertices in the order $a, b, c, d, e, f$, the office graph ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)) has the adjacency matrix ([Definition 6](#def-adjacency-matrix))
>
> $$A_G =
> \begin{bmatrix}
> 0 & 1 & 1 & 0 & 0 & 0
> \\
> 1 & 0 & 1 & 1 & 0 & 0
> \\
> 1 & 1 & 0 & 0 & 1 & 0
> \\
> 0 & 1 & 0 & 0 & 1 & 1
> \\
> 0 & 0 & 1 & 1 & 0 & 1
> \\
> 0 & 0 & 0 & 1 & 1 & 0
> \end{bmatrix}.$$
>
> Row 2 has a 1 in columns 1, 3 and 4, since the neighbors of $b$ are $a$, $c$ and $d$.

> **NOTE:**
>
> **Example 7 (Counting parallel edges)** With its vertices in the order $A, B, C, D$, the bridge graph of [Example: The bridges of Königsberg](../chapters/graphs.llms.md#exm-konigsberg) has the adjacency matrix ([Definition 6](#def-adjacency-matrix))
>
> $$\begin{bmatrix}
> 0 & 2 & 2 & 1
> \\
> 2 & 0 & 0 & 1
> \\
> 2 & 0 & 0 & 1
> \\
> 1 & 1 & 1 & 0
> \end{bmatrix}.$$
>
> The entries 2 count the two parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)) between $A$ and $B$ and the two between $A$ and $C$.

> **NOTE:**
>
> **Example 8 (The adjacency matrix of a directed graph)** With its vertices in the order home, about, blog, contact, the directed graph of [Example: Links between web pages](../chapters/graphs.llms.md#exm-web-links) has the adjacency matrix ([Definition 6](#def-adjacency-matrix))
>
> $$\begin{bmatrix}
> 0 & 1 & 1 & 0
> \\
> 0 & 0 & 0 & 1
> \\
> 1 & 0 & 1 & 1
> \\
> 1 & 0 & 0 & 0
> \end{bmatrix}.$$
>
> The entry in row 1 and column 3 is 1, since home links to blog, and so is the entry in row 3 and column 1, since blog links to home. The entry in row 2 and column 1 is 0, since about does not link to home, although home links to about. The 1 in row 3 and column 3 is the loop at blog. This is the matrix of the relation “links to” ([Definition: Matrix of a relation](../chapters/relations.llms.md#def-relation-matrix), [Remark: Relations and directed graphs](../chapters/graphs.llms.md#rem-relation-digraph-graph)).

> **NOTE:**
>
> *Remark 1* (What the adjacency matrix shows). Let $A_G = (a_{ij})$ be the adjacency matrix ([Definition 6](#def-adjacency-matrix)) of $G$.
>
> - If $G$ is a graph, then $a_{ij} = a_{ji}$ for all $i$ and $j$, since an edge with endpoints $v_i$ and $v_j$ has endpoints $v_j$ and $v_i$.
> - If $G$ is a graph with no loops ([Definition: Loop](../chapters/graphs.llms.md#def-graph-loop)), then row $i$ adds up to $\deg(v_i)$ ([Definition: Degree](../chapters/graphs.llms.md#def-degree)). Some books put 2 on the diagonal for each loop ([Wikipedia contributors 2026b](#ref-wikipedia_adjacency_matrix)), which makes the rows add up to the degrees even with loops.
> - If $G$ is a directed graph, then row $i$ adds up to the out-degree $\deg^+(v_i)$ ([Definition: Out-degree](../chapters/graphs.llms.md#def-out-degree)), and column $i$ adds up to the in-degree $\deg^-(v_i)$ ([Definition: In-degree](../chapters/graphs.llms.md#def-in-degree)).
>
> An adjacency list ([Definition 5](#def-adjacency-list)) of a graph with no loops has $2 {\mathopen{}\left|E\right|\mathclose{}}$ entries, by [Theorem: The handshake theorem](../chapters/graphs.llms.md#thm-handshake), and an adjacency matrix has $n^2$ entries. When there are few edges, as in [Exercise 2](#exr-list-or-table), the list is shorter. When most pairs of vertices are adjacent, the matrix is about as long, and it answers “are $v_i$ and $v_j$ adjacent?” with a single entry.

# Definitions on this page

- [Definition 1 (Complete graph)](#def-complete-graph)
- [Definition 2 (Cycle graph)](#def-cycle-graph)
- [Definition 3 (Bipartite graph)](#def-bipartite)
- [Definition 4 (Subgraph)](#def-subgraph)
- [Definition 5 (Adjacency list)](#def-adjacency-list)
- [Definition 6 (Adjacency matrix)](#def-adjacency-matrix)

# References

Wikipedia contributors. 2026a. *Adjacency List — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Adjacency_list>.

Wikipedia contributors. 2026b. *Adjacency Matrix — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Adjacency_matrix>.

Wikipedia contributors. 2026c. *Bipartite Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Bipartite_graph>.

Wikipedia contributors. 2026d. *Complete Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Complete_graph>.

Wikipedia contributors. 2026e. *Cycle Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Cycle_graph>.

Wikipedia contributors. 2026f. *Hypercube Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Hypercube_graph>.

Back to top
