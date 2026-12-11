# Graphs

Code

Vertices and edges, loops and parallel edges, directed graphs, and degree

Published

Last modified: 2026-12-10 18:29:48 (PST)

> **NOTE:**
>
> The topics of the Graphs pages, and their order, follow the course calendar and Kameron Decker Harris’s Fall 2026 lecture notes on graphs. These on this page come from those notes:
>
> - a graph as a set of vertices and a set of edges, each edge with one or two endpoints;
> - loops, parallel (multiple) edges, simple graphs and directed graphs;
> - adjacent vertices, the degree of a vertex, with a loop counted twice, and the in-degree and out-degree in a directed graph;
> - the handshake theorem, the fact that a graph has an even number of vertices of odd degree, and the sums of the in-degrees and out-degrees, with the proofs of the first two.
>
> Incident edges and neighborhoods are added here. The examples, the exercises and the other proofs are new.

# 1 Vertices and edges

> **NOTE:**
>
> **Exercise 1 (Computers and cables)** An office has six computers, named $a$, $b$, $c$, $d$, $e$ and $f$. A cable joins the two computers in each of these eight pairs:
>
> $${\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{a, c\right\}\mathclose{}}, {\mathopen{}\left\{b, c\right\}\mathclose{}}, {\mathopen{}\left\{b, d\right\}\mathclose{}}, {\mathopen{}\left\{c, e\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{d, f\right\}\mathclose{}}, {\mathopen{}\left\{e, f\right\}\mathclose{}}.$$
>
> Draw a point for each computer and a line for each cable. How many cables have computer $d$ at one end?

> **NOTE:**
>
> *Solution 1*. [Figure 1](#fig-office) is one drawing. The cables with $d$ at one end are ${\mathopen{}\left\{b, d\right\}\mathclose{}}$, ${\mathopen{}\left\{d, e\right\}\mathclose{}}$ and ${\mathopen{}\left\{d, f\right\}\mathclose{}}$, so there are three of them.
>
> [![Six points labeled a to f, joined by eight lines: a to b, a to c, b to c, b to d, c to e, d to e, d to f, and e to f. The outer lines form a hexagon a, b, d, f, e, c, and the lines b to c and d to e run inside the hexagon without crossing any other line.](../images/graphs-office.png)](../images/graphs-office.png "Figure 1: The computers and cables of Exercise 1.")
>
> Figure 1: The computers and cables of [Exercise 1](#exr-office-cables).

> **NOTE:**
>
> **Definition 1 (Graph)** A **[graph](https://en.wiktionary.org/wiki/graph)** $G = (V, E)$ ([Wikipedia contributors 2026c](#ref-wikipedia_graph_discrete_mathematics)) consists of
>
> - a nonempty finite set $V$ ([Definition 10 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-finite-set)), whose elements are called the *vertices* of $G$;
> - a finite set $E$, whose elements are called the *edges* of $G$;
> - for each edge, a set of one or two vertices, called the *endpoints* of the edge.
>
> An edge *joins* its endpoints. To stress that its edges have no direction, $G$ is also called an *undirected* graph.

> **NOTE:**
>
> **Example 1 (The office graph)** The computers and cables of [Exercise 1](#exr-office-cables) form a graph ([Definition 1](#def-graph-vertices-edges)) $G = (V, E)$, with one vertex for each computer and one edge for each cable:
>
> $$\begin{aligned}
> V &= {\mathopen{}\left\{a, b, c, d, e, f\right\}\mathclose{}},
> \\
> E &= {\mathopen{}\left\{{\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{a, c\right\}\mathclose{}}, {\mathopen{}\left\{b, c\right\}\mathclose{}}, {\mathopen{}\left\{b, d\right\}\mathclose{}}, {\mathopen{}\left\{c, e\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{d, f\right\}\mathclose{}}, {\mathopen{}\left\{e, f\right\}\mathclose{}}\right\}\mathclose{}}.
> \end{aligned}$$
>
> Here each edge is written as the set of its endpoints: the edge ${\mathopen{}\left\{b, d\right\}\mathclose{}}$ joins the vertices $b$ and $d$. [Figure 1](#fig-office) draws $G$. We call $G$ the *office graph*.

> **NOTE:**
>
> *Remark 1* (A drawing is not the graph). A graph ([Definition 1](#def-graph-vertices-edges)) says only which vertices are the endpoints of which edges. A drawing of it adds things that are not part of the graph: where the points are, how long and how curved the lines are, and whether two lines cross. Two drawings that put the points in different places draw the same graph, as long as they join the same pairs of points.
>
> Graphs here are different objects from graphs of functions ([Definition 10 in Functions (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/functions.html#def-graph)), just as directed graphs of relations were ([Remark: Two uses of the word “graph”](../chapters/functions-as-relations.llms.md#rem-graph-words)).

> **NOTE:**
>
> **Definition 2 (Loop)** A **[loop](https://en.wiktionary.org/wiki/loop)** ([Wikipedia contributors 2026e](#ref-wikipedia_loop_graph_theory)) is an edge of a graph ([Definition 1](#def-graph-vertices-edges)) that has only one endpoint. It joins that vertex to itself.

> **NOTE:**
>
> **Definition 3 (Parallel edges)** Two different edges of a graph ([Definition 1](#def-graph-vertices-edges)) are **[parallel edges](https://en.wikipedia.org/wiki/Parallel_edges)** ([Wikipedia contributors 2026f](#ref-wikipedia_multiple_edges)) if they have the same set of endpoints.

> **NOTE:**
>
> **Example 2 (A loop and two parallel edges)** The graph in [Figure 2](#fig-loop-parallel) has vertices $p$, $q$, $r$ and $s$, and five edges:
>
> - a loop ([Definition 2](#def-graph-loop)) at $p$;
> - an edge joining $p$ and $q$;
> - two parallel edges ([Definition 3](#def-parallel-edges)) joining $q$ and $r$;
> - an edge joining $r$ and $s$.
>
> The two edges joining $q$ and $r$ have the same set of endpoints, ${\mathopen{}\left\{q, r\right\}\mathclose{}}$, so writing an edge as the set of its endpoints does not tell them apart. We name them instead, say $e_1$ and $e_2$, and say that each has endpoints $q$ and $r$.
>
> [![Four points p, q, r and s in a row. A small loop leaves p and comes back to p. One line joins p and q, two curved lines join q and r, and one line joins r and s.](../images/graphs-loop-parallel.png)](../images/graphs-loop-parallel.png "Figure 2: A graph with a loop at p and two parallel edges between q and r.")
>
> Figure 2: A graph with a loop at $p$ and two parallel edges between $q$ and $r$.

> **NOTE:**
>
> **Example 3 (The bridges of Königsberg)** The city of Königsberg was built on four pieces of land, divided by a river, with seven bridges between them ([Wikipedia contributors 2026g](#ref-wikipedia_seven_bridges_of_konigsberg)). Name the pieces of land $A$, $B$, $C$ and $D$, where $A$ is an island. Two bridges joined $A$ and $B$, two joined $A$ and $C$, and one bridge joined each of the pairs ${\mathopen{}\left\{A, D\right\}\mathclose{}}$, ${\mathopen{}\left\{B, D\right\}\mathclose{}}$ and ${\mathopen{}\left\{C, D\right\}\mathclose{}}$.
>
> [Figure 3](#fig-konigsberg) draws the graph ([Definition 1](#def-graph-vertices-edges)) with a vertex for each piece of land and an edge for each bridge. It has two pairs of parallel edges ([Definition 3](#def-parallel-edges)), and no loops ([Definition 2](#def-graph-loop)).
>
> [![Four points A, B, C and D. A is in the middle of a column, with B above and C below. Two curved lines join A and B, two curved lines join A and C, and single lines join A to D, B to D and C to D, where D is to the right.](../images/graphs-konigsberg.png)](../images/graphs-konigsberg.png "Figure 3: The bridges of Königsberg as a graph: a vertex for each piece of land, and an edge for each bridge.")
>
> Figure 3: The bridges of Königsberg as a graph: a vertex for each piece of land, and an edge for each bridge.

> **NOTE:**
>
> **Definition 4 (Simple graph)** A graph ([Definition 1](#def-graph-vertices-edges)) is **simple** ([Wikipedia contributors 2026c](#ref-wikipedia_graph_discrete_mathematics)) if it has no loops ([Definition 2](#def-graph-loop)) and no parallel edges ([Definition 3](#def-parallel-edges)).

> **NOTE:**
>
> **Example 4 (Simple or not)**  
>
> - The office graph of [Example 1](#exm-office-graph) is simple ([Definition 4](#def-simple-graph)): each of its edges has two endpoints, and no two of its edges have the same endpoints.
> - The graph of [Example 2](#exm-loop-parallel) is not simple, since it has a loop and two parallel edges.
> - The bridge graph of [Example 3](#exm-konigsberg) is not simple, since it has parallel edges.
>
> In a simple graph, each edge is the only edge with its two endpoints, so writing each edge as the set of its endpoints, as in [Example 1](#exm-office-graph), names every edge exactly once.

> **NOTE:**
>
> **Definition 5 (Directed graph (digraph))** A **directed graph**, or **digraph**, $G = (V, E)$ ([Wikipedia contributors 2026b](#ref-wikipedia_directed_graph)) consists of
>
> - a nonempty finite set $V$ of vertices;
> - a finite set $E$ of edges;
> - for each edge, a vertex where it *starts* and a vertex where it *ends*.
>
> An edge that starts at $u$ and ends at $v$ goes *from* $u$ *to* $v$. Two different edges of a directed graph are parallel edges ([Definition 3](#def-parallel-edges)) if they start at the same vertex and end at the same vertex. When $G$ has no parallel edges, we write each edge from $u$ to $v$ as the ordered pair $(u, v)$ ([Definition 31 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-ordered-pair)). An edge that starts and ends at the same vertex is a loop, as in [Definition 2](#def-graph-loop).

> **NOTE:**
>
> **Example 5 (Links between web pages)** A small website has four pages: home, about, blog and contact. [Figure 4](#fig-web) draws the directed graph ([Definition 5](#def-directed-graph)) with a vertex for each page and an edge from page $u$ to page $v$ when $u$ links to $v$. Its edges are
>
> $$\begin{aligned}
> & (\text{home}, \text{about}), (\text{home}, \text{blog}), (\text{about}, \text{contact}),
> \\
> & (\text{blog}, \text{home}), (\text{blog}, \text{blog}), (\text{blog}, \text{contact}), (\text{contact}, \text{home}).
> \end{aligned}$$
>
> The blog links to itself, so the edge $(\text{blog}, \text{blog})$ is a loop. The edges $(\text{home}, \text{blog})$ and $(\text{blog}, \text{home})$ are different edges: one starts at home and the other starts at blog.
>
> [![Four circles labeled home, about, blog and contact at the corners of a rectangle, with home at the top left, about at the top right, blog at the bottom left and contact at the bottom right. Arrows go from home to about, from home to blog, from blog to home, from blog back to itself, from blog to contact, from about to contact, and from contact to home.](../images/graphs-web.png)](../images/graphs-web.png "Figure 4: The links between the four pages of a website.")
>
> Figure 4: The links between the four pages of a website.

> **NOTE:**
>
> *Remark 2* (Relations and directed graphs). Let $R$ be a relation on a set $A$. The drawing of [Definition: Directed graph of a relation](../chapters/relations.llms.md#def-relation-digraph) draws the directed graph ([Definition 5](#def-directed-graph)) with vertex set $A$ and edge set $R$. That directed graph has no parallel edges, since $R$ is a set and has each pair at most once. Going the other way, the edges of a directed graph with no parallel edges form a relation on its vertex set. The links of [Example 5](#exm-web-links) form the relation “links to” on the set of four pages.

# 2 Degree

> **NOTE:**
>
> **Exercise 2 (Adding up the cables)** For each computer of [Exercise 1](#exr-office-cables), count the cables that have that computer at one end. What is the sum of these six counts?

> **NOTE:**
>
> *Solution 2*. From [Figure 1](#fig-office), the counts are
>
> | Computer | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ |
> |:--------:|:---:|:---:|:---:|:---:|:---:|:---:|
> |  Cables  |  2  |  3  |  3  |  3  |  3  |  2  |
>
> and their sum is $2 + 3 + 3 + 3 + 3 + 2 = 16$. That is twice the number of cables, 8, since each cable has two ends and is counted once at each.

> **NOTE:**
>
> **Definition 6 (Adjacent vertices (neighbors))** Two vertices $u$ and $v$ of a graph ([Definition 1](#def-graph-vertices-edges)) are **adjacent**, or **neighbors**, if some edge has endpoints $u$ and $v$.

> **NOTE:**
>
> **Example 6 (Neighbors in the office graph)** In the office graph ([Example 1](#exm-office-graph)), the neighbors ([Definition 6](#def-adjacent)) of $b$ are $a$, $c$ and $d$. The vertices $a$ and $f$ are not adjacent, since no edge has endpoints $a$ and $f$. In the graph of [Example 2](#exm-loop-parallel), the loop at $p$ makes $p$ adjacent to itself.

> **NOTE:**
>
> **Definition 7 (Incident)** An edge of a graph ([Definition 1](#def-graph-vertices-edges)) is **[incident](https://en.wiktionary.org/wiki/incident)** with each of its endpoints.

> **NOTE:**
>
> **Example 7 (Edges at a vertex of the office graph)** In the office graph ([Example 1](#exm-office-graph)), the edges incident ([Definition 7](#def-incident)) with $e$ are ${\mathopen{}\left\{c, e\right\}\mathclose{}}$, ${\mathopen{}\left\{d, e\right\}\mathclose{}}$ and ${\mathopen{}\left\{e, f\right\}\mathclose{}}$. The edge ${\mathopen{}\left\{c, e\right\}\mathclose{}}$ is incident with $c$ and with $e$, and with no other vertex.

> **NOTE:**
>
> **Definition 8 (Neighborhood)** The **[neighborhood](https://en.wiktionary.org/wiki/neighborhood)** $N(v)$ of a vertex $v$ of a graph ([Definition 1](#def-graph-vertices-edges)) is the set of neighbors ([Definition 6](#def-adjacent)) of $v$.

> **NOTE:**
>
> **Example 8 (Neighborhoods with a loop and parallel edges)** In the graph of [Example 2](#exm-loop-parallel),
>
> $$N(p) = {\mathopen{}\left\{p, q\right\}\mathclose{}}, \qquad N(q) = {\mathopen{}\left\{p, r\right\}\mathclose{}}, \qquad N(r) = {\mathopen{}\left\{q, s\right\}\mathclose{}}, \qquad N(s) = {\mathopen{}\left\{r\right\}\mathclose{}}.$$
>
> The loop at $p$ puts $p$ in its own neighborhood ([Definition 8](#def-neighborhood)). The two parallel edges joining $q$ and $r$ put $r$ in $N(q)$ only once, since $N(q)$ is a set.

> **NOTE:**
>
> **Definition 9 (Degree)** The **[degree](https://en.wiktionary.org/wiki/degree)** $\deg(v)$ of a vertex $v$ of a graph ([Definition 1](#def-graph-vertices-edges)) ([Wikipedia contributors 2026a](#ref-wikipedia_degree_graph_theory)) is the number of edges that have $v$ as an endpoint, where each loop ([Definition 2](#def-graph-loop)) at $v$ counts twice.

> **NOTE:**
>
> **Example 9 (Degrees with a loop)** In the graph of [Example 2](#exm-loop-parallel) ([Figure 2](#fig-loop-parallel)), $\deg(p) = 2 + 1 = 3$ ([Definition 9](#def-degree)), since the loop at $p$ counts twice and one more edge joins $p$ to $q$. Both parallel edges ([Definition 3](#def-parallel-edges)) count at $q$ and at $r$, so
>
> $$\deg(q) = 3, \quad \deg(r) = 3, \quad \deg(s) = 1.$$
>
> Each edge has two ends, and a loop has both of its ends at the same vertex. Counting a loop twice makes $\deg(v)$ the number of ends of edges at $v$.

> **NOTE:**
>
> **Theorem 1 (The handshake theorem)** For every graph $G = (V, E)$ ([Definition 1](#def-graph-vertices-edges)),
>
> $$\sum_{v \in V} \deg(v) = 2 {\mathopen{}\left|E\right|\mathclose{}},$$
>
> where $\deg(v)$ is the degree ([Definition 9](#def-degree)) of $v$ and ${\mathopen{}\left|E\right|\mathclose{}}$ is the number of edges ([Definition 11 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-cardinality)). It is called the handshake theorem ([Wikipedia contributors 2026d](#ref-wikipedia_handshaking_lemma)) because, when the vertices are the people at a party and the edges are the handshakes between them, it says that the numbers of hands that the people shook add up to twice the number of handshakes.

> **NOTE:**
>
> *Proof*. Each edge has two ends. An edge with two endpoints has one end at each endpoint, and a loop has both ends at its one endpoint. We count the set of all ends of all edges in two ways.
>
> Counted edge by edge, each edge gives two ends, so there are $2 {\mathopen{}\left|E\right|\mathclose{}}$ ends.
>
> Counted vertex by vertex, the ends at $v$ are one end of each non-loop edge with endpoint $v$ and two ends of each loop at $v$. That is $\deg(v)$ ends, by [Definition 9](#def-degree), and each end is at exactly one vertex, so there are $\sum_{v \in V} \deg(v)$ ends.
>
> The two counts count the same set, so they are equal.

> **NOTE:**
>
> **Example 10 (Checking the handshake theorem)** In the office graph ([Example 1](#exm-office-graph)), the degrees add up to 16 ([Solution 2](#sol-degree-sum)), and $2 {\mathopen{}\left|E\right|\mathclose{}} = 2 \cdot 8 = 16$. In the graph of [Example 2](#exm-loop-parallel), the degrees of [Example 9](#exm-degree) add up to $3 + 3 + 3 + 1 = 10$, and $2 {\mathopen{}\left|E\right|\mathclose{}} = 2 \cdot 5 = 10$, as [Theorem 1](#thm-handshake) says.

> **NOTE:**
>
> **Corollary 1 (An even number of odd degrees)** Every graph ([Definition 1](#def-graph-vertices-edges)) has an even number of vertices of odd degree ([Definition 9](#def-degree)).

> **NOTE:**
>
> *Proof*. Let $G = (V, E)$ be a graph, let $O$ be the set of vertices of odd degree, and let $N$ be the set of vertices of even degree. By [Theorem 1](#thm-handshake),
>
> $$\sum_{v \in O} \deg(v) = 2 {\mathopen{}\left|E\right|\mathclose{}} - \sum_{v \in N} \deg(v).$$
>
> The right side is an even number minus a sum of even numbers, so it is even ([Definition 10 in Inference and Direct Proof (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/direct-proof.html#def-even-odd)). The left side is a sum of ${\mathopen{}\left|O\right|\mathclose{}}$ odd numbers. Pair the odd numbers off two at a time. The sum of each pair is even. If ${\mathopen{}\left|O\right|\mathclose{}}$ were odd, one odd number would be left over, and the left side would be an even number plus an odd number, which is odd. So ${\mathopen{}\left|O\right|\mathclose{}}$ cannot be odd, and it is even.

> **NOTE:**
>
> **Example 11 (Degrees that no graph has)** No graph has five vertices with degrees 4, 3, 3, 2 and 1. Such a graph would have three vertices of odd degree, the two of degree 3 and the one of degree 1, and [Corollary 1](#cor-odd-degree) says that the number of vertices of odd degree is even. Equivalently, by [Theorem 1](#thm-handshake), the degrees would add up to $4 + 3 + 3 + 2 + 1 = 13$, which is not twice a number of edges.

> **NOTE:**
>
> **Definition 10 (Out-degree)** The **[out-degree](https://en.wikipedia.org/wiki/Out-degree)** $\deg^+(v)$ of a vertex $v$ of a directed graph ([Definition 5](#def-directed-graph)) ([Wikipedia contributors 2026b](#ref-wikipedia_directed_graph)) is the number of edges that start at $v$.

> **NOTE:**
>
> **Definition 11 (In-degree)** The **[in-degree](https://en.wikipedia.org/wiki/In-degree)** $\deg^-(v)$ of a vertex $v$ of a directed graph ([Definition 5](#def-directed-graph)) ([Wikipedia contributors 2026b](#ref-wikipedia_directed_graph)) is the number of edges that end at $v$.

> **NOTE:**
>
> **Theorem 2 (Degrees in a directed graph)** For every directed graph $G = (V, E)$ ([Definition 5](#def-directed-graph)),
>
> $$\sum_{v \in V} \deg^+(v) = {\mathopen{}\left|E\right|\mathclose{}} = \sum_{v \in V} \deg^-(v),$$
>
> where $\deg^+$ is the out-degree ([Definition 10](#def-out-degree)) and $\deg^-$ is the in-degree ([Definition 11](#def-in-degree)).

> **NOTE:**
>
> *Proof*. Each edge starts at exactly one vertex, so sorting the edges by the vertex where they start puts each edge in exactly one group. The group of $v$ has $\deg^+(v)$ edges, so the sizes of the groups add up to $\sum_{v \in V} \deg^+(v) = {\mathopen{}\left|E\right|\mathclose{}}$. Sorting the edges by the vertex where they end gives $\sum_{v \in V} \deg^-(v) = {\mathopen{}\left|E\right|\mathclose{}}$ in the same way.

> **NOTE:**
>
> **Example 12 (Degrees of the web pages)** In the directed graph of [Example 5](#exm-web-links):
>
> |        Page         | home | about | blog | contact | Sum |
> |:-------------------:|:----:|:-----:|:----:|:-------:|:---:|
> | Out-degree $\deg^+$ |  2   |   1   |  3   |    1    |  7  |
> | In-degree $\deg^-$  |  2   |   1   |  2   |    2    |  7  |
>
> Both rows add up to 7, the number of edges, as [Theorem 2](#thm-directed-degrees) says. The loop at blog counts once in its out-degree ([Definition 10](#def-out-degree)) and once in its in-degree ([Definition 11](#def-in-degree)).

# Definitions on this page

- [Definition 1 (Graph)](#def-graph-vertices-edges)
- [Definition 2 (Loop)](#def-graph-loop)
- [Definition 3 (Parallel edges)](#def-parallel-edges)
- [Definition 4 (Simple graph)](#def-simple-graph)
- [Definition 5 (Directed graph (digraph))](#def-directed-graph)
- [Definition 6 (Adjacent vertices (neighbors))](#def-adjacent)
- [Definition 7 (Incident)](#def-incident)
- [Definition 8 (Neighborhood)](#def-neighborhood)
- [Definition 9 (Degree)](#def-degree)
- [Definition 10 (Out-degree)](#def-out-degree)
- [Definition 11 (In-degree)](#def-in-degree)

# References

Wikipedia contributors. 2026a. *Degree (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Degree_(graph_theory)>.

Wikipedia contributors. 2026b. *Directed Graph — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Directed_graph>.

Wikipedia contributors. 2026c. *Graph (Discrete Mathematics) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)>.

Wikipedia contributors. 2026d. *Handshaking Lemma — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Handshaking_lemma>.

Wikipedia contributors. 2026e. *Loop (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Loop_(graph_theory)>.

Wikipedia contributors. 2026f. *Multiple Edges — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Multiple_edges>.

Wikipedia contributors. 2026g. *Seven Bridges of Königsberg — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg>.

Back to top
