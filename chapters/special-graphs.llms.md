# Special Graphs and Representations

Code

Complete, cycle and bipartite graphs, subgraphs and induced subgraphs, isomorphic graphs, and adjacency lists and matrices

Published

Last modified: 2026-12-31 13:34:35 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on graphs:
>
> - [complete graphs](#def-complete-graph) $K_n$, [cycle graphs](#def-cycle-graph) $C_n$, [bipartite graphs](#def-bipartite), [subgraphs](#def-subgraph), and [induced subgraphs](#def-induced-subgraph);
> - isomorphic graphs, and invariants (numbers of vertices and edges, degrees, connectedness) that show two graphs are not isomorphic;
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
> **Definition 1 (Complete graph)** For a positive integer $n$, a **[complete graph](https://en.wiktionary.org/wiki/complete_graph)** $K_n$ [\[1\]](#ref-wikipedia_complete_graph) is a simple graph ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)) with $n$ vertices in which every two different vertices are adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)). Two complete graphs with $n$ vertices differ only in the names of their vertices, so we write $K_n$ for any of them.

> **NOTE:**
>
> Trefor Bazett defines complete and connected graphs and subgraphs in [Properties in Graph Theory: Complete, Connected, Subgraph, Induced Subgraph](https://www.youtube.com/watch?v=gC0RNpD2P1Y) (4 min) [\[2\]](#ref-bazettdiscrete).
>
> Luvreet Sangha defines the complete graph in [7.1.2 Complete Graph](https://www.youtube.com/watch?v=CmboZqIzsfI) (9 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 1 (The first five complete graphs)** [Figure 1](#fig-complete-small) draws the [complete graphs](#def-complete-graph) $K_1$ to $K_5$. Each has one [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) between every two of its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges).
>
> [![Five drawings side by side, labeled K 1 to K 5. K 1 is one point. K 2 is two points joined by a line. K 3 is a triangle. K 4 is four points at the corners of a diamond with all six lines between them, the two diagonals crossing. K 5 is five points at the corners of a pentagon with all ten lines between them, forming a five-pointed star inside the pentagon.](../images/graphs-complete-small.svg)](../images/graphs-complete-small.svg "Figure 1: The complete graphs from K_1 up to K_5.")
>
> Figure 1: The [complete graphs](#def-complete-graph) from $K_1$ up to $K_5$.

> **NOTE:**
>
> **Example 2 (Counting the edges of small complete graphs)**  
>
> The [complete graphs](#def-complete-graph) of [Example 1](#exm-complete-small) have these numbers of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges):
>
> - $K_1$: a single [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) with no edges.
> - $K_2$: 1 edge.
> - $K_3$: a triangle, with 3 edges.
> - $K_4$: 6 edges.
> - $K_5$: 10 edges.

> **NOTE:**
>
> **Example 3 (The tournament graph)** The graph of [Solution 1](#sol-round-robin), with a vertex for each member and an edge for each game, is a complete graph on 8 vertices, $K_8$ ([Definition 1](#def-complete-graph)).

> **NOTE:**
>
> **Definition 2 (Cycle graph)** For an integer $n \ge 3$, a **[cycle graph](https://en.wikipedia.org/wiki/Cycle_graph)** $C_n$ [\[4\]](#ref-wikipedia_cycle_graph) is a simple graph ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)) with vertices $v_1, \ldots, v_n$ and the $n$ edges
>
> $${\mathopen{}\left\{v_1, v_2\right\}\mathclose{}}, {\mathopen{}\left\{v_2, v_3\right\}\mathclose{}}, \ldots, {\mathopen{}\left\{v_{n - 1}, v_n\right\}\mathclose{}}, {\mathopen{}\left\{v_n, v_1\right\}\mathclose{}}.$$
>
> Going along these edges in order from $v_1$ visits every vertex and returns to $v_1$. Two cycle graphs with $n$ vertices differ only in the names of their vertices, so we write $C_n$ for any of them.

> **NOTE:**
>
> **Example 4 (The first four cycle graphs)** [Figure 2](#fig-cycle-small) draws the [cycle graphs](#def-cycle-graph) $C_3$ to $C_6$. Each has as many [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) as [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges), and every vertex has [degree](../chapters/graphs.llms.md#def-degree) 2.
>
> [![Four drawings side by side, labeled C 3 to C 6: a triangle, a square standing on a corner, a pentagon and a hexagon. In each one the points are named v 1, v 2 and so on, clockwise from the top, and each point is joined only to the points before and after it, with the last joined to v 1.](../images/graphs-cycle-small.svg)](../images/graphs-cycle-small.svg "Figure 2: The cycle graphs from C_3 to C_6.")
>
> Figure 2: The [cycle graphs](#def-cycle-graph) from $C_3$ to $C_6$.

> **NOTE:**
>
> **Example 5 (A round table)** Nine people sit around a round table. The graph with a vertex for each person, and an edge between each two people who sit next to each other, is a cycle graph on 9 vertices, $C_9$ ([Definition 2](#def-cycle-graph)): going around the table visits each person once, and each person sits next to exactly two others.

> **NOTE:**
>
> **Definition 3 (Bipartite graph)** A graph $G = (V, E)$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is **bipartite** [\[5\]](#ref-wikipedia_bipartite_graph) if there are two sets $V_1$ and $V_2$ with $V_1 \cup V_2 = V$ and $V_1 \cap V_2 = \emptyset$ ([Definition 1 in Set Operations (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-union), [Definition 3 in Set Operations (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/set-operations.html#def-intersection)), such that every edge has one endpoint in $V_1$ and the other endpoint in $V_2$.

> **NOTE:**
>
> Luvreet Sangha defines bipartite graphs in [7.1.6 Bipartite Graphs](https://www.youtube.com/watch?v=Fn5YJhGOJVg) (11 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 6 (The cube graph)**  
>
> Let $Q_3$ be the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) whose [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) are the eight bit [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of length 3, with an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) between two strings when they differ in exactly one position [\[6\]](#ref-wikipedia_hypercube_graph). For example, $000$ and $010$ are [adjacent](../chapters/graphs.llms.md#def-adjacent), but $000$ and $011$ are not.

> **NOTE:**
>
> **Example 7 (The cube graph is bipartite)**  
>
> Take the cube [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $Q_3$ of [Example 6](#exm-cube-graph). Let $V_1$ be the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) with an [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) number of ones, and $V_2$ the strings with an [odd](https://morrison-lab.github.io/mcs/chapters/sets.html#def-odd) number of ones:
>
> $$V_1 = {\mathopen{}\left\{000, 011, 101, 110\right\}\mathclose{}}, \qquad V_2 = {\mathopen{}\left\{001, 010, 100, 111\right\}\mathclose{}}.
> \tag{1}$$
>
> An [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) [joins](../chapters/graphs.llms.md#def-edge-joins) two strings that differ in exactly one position. Changing one position of a string changes its number of ones by exactly one, from even to odd or from odd to even. So every edge has one [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges) in $V_1$ and the other in $V_2$, and $Q_3$ is [bipartite](#def-bipartite).

> **NOTE:**
>
> **Example 8 (Drawing the cube graph)** [Figure 3](#fig-cube) draws the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $Q_3$ of [Example 6](#exm-cube-graph) as a cube. The shaded [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) have an [even](https://morrison-lab.github.io/mcs/chapters/sets.html#def-even-odd) number of ones, and form the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $V_1$ of [Example 7](#exm-cube-bipartite). Every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) [joins](../chapters/graphs.llms.md#def-edge-joins) a shaded string to an unshaded one.
>
> [![Eight circles labeled with the bit strings of length 3, drawn as an outer square 000, 100, 110, 010 and an inner square 001, 101, 111, 011, with each outer corner joined to the inner corner whose label differs in the last position. Lines join exactly the strings that differ in one position. The strings 000, 011, 101, and 110 are shaded gray, and every line joins a shaded circle to an unshaded one.](../images/graphs-cube.svg)](../images/graphs-cube.svg "Figure 3: The cube graph Q_3, with the strings in V_1 shaded.")
>
> Figure 3: The cube [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $Q_3$, with the [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) in $V_1$ shaded.

> **NOTE:**
>
> **Definition 4 (Subgraph)** A **[subgraph](https://en.wiktionary.org/wiki/subgraph)** of a graph $G = (V, E)$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is a graph $H = (W, F)$ with $W \subseteq V$ and $F \subseteq E$ ([Definition 1 in Subsets (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset)), where each edge of $F$ has the same endpoints in $H$ as in $G$. Since $H$ is a graph, the endpoints of each edge of $F$ are in $W$.

> **NOTE:**
>
> **Example 9 (Leaving out a computer)** Take the computer $b$ out of the [office](../chapters/graphs.llms.md#exm-office-graph), with its cables to $a$, $c$, and $d$. What is left, drawn in [Figure 4](#fig-office-minus-b), is a [subgraph](#def-subgraph) of the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) set ${\mathopen{}\left\{a, c, d, e, f\right\}\mathclose{}}$ and the five [edges](../chapters/graphs.llms.md#def-graph-vertices-edges)
>
> $${\mathopen{}\left\{a, c\right\}\mathclose{}}, {\mathopen{}\left\{c, e\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{d, f\right\}\mathclose{}}, {\mathopen{}\left\{e, f\right\}\mathclose{}}.
> \tag{2}$$
>
> [![Five labeled points: a on the left, c and e along the bottom, d above e, and f on the right. Lines join a to c, c to e, e to d, d to f, and e to f, so d, e, and f form a triangle.](../images/graphs-office-minus-b.svg)](../images/graphs-office-minus-b.svg "Figure 4: The office graph with computer b and its three cables taken out.")
>
> Figure 4: The office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with computer $b$ and its three cables taken out.

> **NOTE:**
>
> **Example 10 (Keeping a cable without its computer)**  
>
> Take the computer $b$ out of the office ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)), but keep the cable ${\mathopen{}\left\{b, d\right\}\mathclose{}}$. What is left is not a [subgraph](#def-subgraph) of the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), since the [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges) $b$ of that [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) is no longer a [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges). For this reason, [Example 9](#exm-subgraph) takes out all three cables of $b$: ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, and ${\mathopen{}\left\{b, d\right\}\mathclose{}}$.

> **NOTE:**
>
> **Exercise 2 (Every cable among four computers)** Take the [office graph](../chapters/graphs.llms.md#exm-office-graph), and keep only the computers $b$, $c$, $d$, and $e$.
>
> Which cables join two of these four computers?

> **NOTE:**
>
> *Solution 2*. Four cables do: ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, ${\mathopen{}\left\{b, d\right\}\mathclose{}}$, ${\mathopen{}\left\{c, e\right\}\mathclose{}}$, and ${\mathopen{}\left\{d, e\right\}\mathclose{}}$. Each of the other four cables has $a$ or $f$ as an [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges).

> **NOTE:**
>
> **Definition 5 (Induced subgraph)** Let $G = (V, E)$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), and let $W \subseteq V$ be a nonempty [subset](https://morrison-lab.github.io/mcs/chapters/subsets.html#def-subset). The **induced subgraph** of $G$ on $W$ is the [subgraph](#def-subgraph) whose vertex set is $W$ and whose [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) are all the edges of $G$ with every [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges) in $W$ [\[7\]](#ref-wiktionary_induced_subgraph), [\[8\]](#ref-wikipedia_induced_subgraph):
>
> $$(W, F),
> \quad\text{where }
> F = {\mathopen{}\left\{e \in E : \text{every endpoint of } e \text{ is in } W\right\}\mathclose{}}.
> \tag{3}$$

> **NOTE:**
>
> **Example 11 (Two subgraphs with the same vertices)** [Figure 5](#fig-induced-subgraph) draws the [office graph](../chapters/graphs.llms.md#exm-office-graph), and then two of its [subgraphs](#def-subgraph), each with vertex set ${\mathopen{}\left\{b, c, d, e\right\}\mathclose{}}$. The middle one is [induced](#def-induced-subgraph), because it has all four [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) of [Solution 2](#sol-four-computers). The right one is not, because it lacks the edge ${\mathopen{}\left\{b, c\right\}\mathclose{}}$.
>
> [![Three drawings side by side. On the left, the office graph, with six vertices a to f and eight edges, has the vertices b, c, d, and e shaded. In the middle, only b, c, d, and e are left, with the four edges bc, bd, ce, and de. On the right, the same four vertices have only the three edges bd, ce, and de.](../images/graphs-induced.svg)](../images/graphs-induced.svg "Figure 5: The office graph, an induced subgraph, and a subgraph on the same four vertices that lacks an edge. Kept vertices are shaded.")
>
> Figure 5: The office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), an [induced subgraph](#def-induced-subgraph), and a [subgraph](#def-subgraph) on the same four vertices that lacks an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges). Kept vertices are shaded.

# 2 Isomorphic graphs

> **NOTE:**
>
> **Exercise 3 (Two descriptions of one network)** Two technicians each describe the cables of a five-computer network. The first names the computers $1$, $2$, $3$, $4$, and $5$, and the second names them $p$, $q$, $r$, $s$, and $t$. They [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) these cables:
>
> $$\begin{aligned}
> \text{first:} & \quad {\mathopen{}\left\{1, 2\right\}\mathclose{}}, {\mathopen{}\left\{2, 3\right\}\mathclose{}}, {\mathopen{}\left\{3, 4\right\}\mathclose{}}, {\mathopen{}\left\{4, 5\right\}\mathclose{}}, {\mathopen{}\left\{5, 1\right\}\mathclose{}}
> \\
> \text{second:} & \quad {\mathopen{}\left\{p, r\right\}\mathclose{}}, {\mathopen{}\left\{r, t\right\}\mathclose{}}, {\mathopen{}\left\{t, q\right\}\mathclose{}}, {\mathopen{}\left\{q, s\right\}\mathclose{}}, {\mathopen{}\left\{s, p\right\}\mathclose{}}
> \end{aligned}
> \tag{4}$$
>
> Could the two lists describe the same network, with the computers named differently? If so, say which letter each number could be.

> **NOTE:**
>
> *Solution 3*. Yes. In the first list, the cables join the computers in the order $1, 2, 3, 4, 5$ and back to $1$. In the second list, they join $p, r, t, q, s$ and back to $p$. Name $1, 2, 3, 4, 5$ as $p, r, t, q, s$, in that order. Then each cable of the first list becomes a cable of the second:
>
> $${\mathopen{}\left\{1, 2\right\}\mathclose{}} \mapsto {\mathopen{}\left\{p, r\right\}\mathclose{}}, \quad
> {\mathopen{}\left\{2, 3\right\}\mathclose{}} \mapsto {\mathopen{}\left\{r, t\right\}\mathclose{}}, \quad
> {\mathopen{}\left\{3, 4\right\}\mathclose{}} \mapsto {\mathopen{}\left\{t, q\right\}\mathclose{}}, \quad
> {\mathopen{}\left\{4, 5\right\}\mathclose{}} \mapsto {\mathopen{}\left\{q, s\right\}\mathclose{}}, \quad
> {\mathopen{}\left\{5, 1\right\}\mathclose{}} \mapsto {\mathopen{}\left\{s, p\right\}\mathclose{}}.$$
>
> These are five different cables of the second list, and it has only five, so every cable of the second list comes from one of the first.

> **NOTE:**
>
> **Definition 6 (Graph isomorphism)** Let $G = (V_G, E_G)$ and $H = (V_H, E_H)$ be simple graphs ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)). An **[isomorphism](https://en.wiktionary.org/wiki/isomorphism)** from $G$ to $H$ [\[9\]](#ref-wikipedia_graph_isomorphism) is a bijective function ([Definition: Bijective function (bijection)](../chapters/functions-as-relations.llms.md#def-bijective)) $f : V_G \to V_H$ such that, for every two vertices $u$ and $v$ of $G$,
>
> $$u \text{ and } v \text{ are adjacent in } G
> \quad\text{if and only if}\quad
> f(u) \text{ and } f(v) \text{ are adjacent in } H$$
>
> ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)). $G$ and $H$ are *isomorphic*, written $G \cong H$, when there is an isomorphism from $G$ to $H$. The word comes from the Greek *isos*, “equal”, and *morphē*, “form”: isomorphic graphs have the same form and differ only in the names of their vertices.

> **NOTE:**
>
> Luvreet Sangha defines graph isomorphisms in [7.1.9 Graph Isomorphisms](https://www.youtube.com/watch?v=IHKElSRkuc0) (15 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 12 (The two networks are isomorphic)** Let $G$ and $H$ be the [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) of the first and second cable [lists](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) in [Exercise 3](#exr-same-network). Let $f$ send $1, 2, 3, 4, 5$ to $p, r, t, q, s$, in order.
>
> - $f$ is [bijective](../chapters/functions-as-relations.llms.md#def-bijective), since its five values are the letters $p$ to $t$.
> - $f$ sends each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) of $G$ to an edge of $H$, and [each edge of](#sol-same-network) $H$ comes from one of $G$.
> - If ${\mathopen{}\left\{f(u), f(v)\right\}\mathclose{}}$ is an edge of $H$, it comes from ${\mathopen{}\left\{u, v\right\}\mathclose{}}$, since $f$ is [injective](../chapters/functions-as-relations.llms.md#def-injective), so $u$ and $v$ are [adjacent](../chapters/graphs.llms.md#def-adjacent) in $G$.
>
> So $f$ is an [isomorphism](#def-isomorphism), and $G \cong H$.

> **NOTE:**
>
> **Example 13 (Drawing the two networks)** [Figure 6](#fig-same-network) draws the [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$ and $H$ of [Example 12](#exm-same-network), each with its names in order, clockwise from the top. $G$ looks like a pentagon and $H$ looks like a star, but the [isomorphism](#def-isomorphism) of [Example 12](#exm-same-network) sends the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) of one to the edges of the other.
>
> [![Two graphs with five vertices each, placed around a circle. On the left, the vertices 1 to 5 are joined in order to make a pentagon: 1 to 2, 2 to 3, 3 to 4, 4 to 5, and 5 to 1. On the right, the vertices p, q, r, s, and t are joined to make a five-pointed star: p to r, r to t, t to q, q to s, and s to p.](../images/graphs-same-network.svg)](../images/graphs-same-network.svg "Figure 6: Two isomorphic graphs: G on the left and H on the right.")
>
> Figure 6: Two [isomorphic](#def-isomorphism) [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges): $G$ on the left and $H$ on the right.

> **NOTE:**
>
> **Example 14 (Two cycle graphs with five vertices)**  
>
> The [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$ and $H$ of [Example 12](#exm-same-network) are both [cycle graphs](#def-cycle-graph) $C_5$.
>
> - The [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) of $G$ [join](../chapters/graphs.llms.md#def-edge-joins) its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $1, 2, 3, 4, 5$, and then back to $1$.
> - The edges of $H$ join its vertices in the order $p, r, t, q, s$, and then back to $p$. The alphabetical names hide that order.

> **NOTE:**
>
> **Theorem 1 (What an isomorphism keeps)** Let $f$ be an isomorphism ([Definition 6](#def-isomorphism)) from a simple graph $G = (V_G, E_G)$ to a simple graph $H = (V_H, E_H)$. Then
>
> - $G$ and $H$ have the same number of vertices;
> - $G$ and $H$ have the same number of edges;
> - $\deg(f(v)) = \deg(v)$ for every vertex $v$ of $G$ ([Definition: Degree](../chapters/graphs.llms.md#def-degree)), so $G$ and $H$ have the same list of degrees, in decreasing order;
> - $G$ is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) if and only if $H$ is connected.

> **NOTE:**
>
> *Proof*. **Vertices.** $f$ is a bijection from $V_G$ to $V_H$, so ${\mathopen{}\left|V_G\right|\mathclose{}} = {\mathopen{}\left|V_H\right|\mathclose{}}$ ([Definition 2 in Cardinality (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-cardinality)).
>
> **Edges.** In a simple graph, each edge is the only edge with its two endpoints, so we name an edge by the set ${\mathopen{}\left\{u, v\right\}\mathclose{}}$ of its endpoints. Let $g$ send the edge ${\mathopen{}\left\{u, v\right\}\mathclose{}}$ of $G$ to ${\mathopen{}\left\{f(u), f(v)\right\}\mathclose{}}$, which is an edge of $H$ by [Definition 6](#def-isomorphism).
>
> - $g$ is injective ([Definition: Injective function (one-to-one function)](../chapters/functions-as-relations.llms.md#def-injective)). Suppose ${\mathopen{}\left\{f(u), f(v)\right\}\mathclose{}} = {\mathopen{}\left\{f(x), f(y)\right\}\mathclose{}}$. Since $f$ is injective, ${\mathopen{}\left\{u, v\right\}\mathclose{}} = {\mathopen{}\left\{x, y\right\}\mathclose{}}$.
> - $g$ is surjective ([Definition: Surjective function (onto function)](../chapters/functions-as-relations.llms.md#def-surjective)). Let ${\mathopen{}\left\{a, b\right\}\mathclose{}}$ be an edge of $H$. Since $f$ is surjective, $a = f(u)$ and $b = f(v)$ for some vertices $u$ and $v$ of $G$. By [Definition 6](#def-isomorphism), $u$ and $v$ are adjacent in $G$, so ${\mathopen{}\left\{a, b\right\}\mathclose{}} = g({\mathopen{}\left\{u, v\right\}\mathclose{}})$.
>
> So $g$ is a bijection from $E_G$ to $E_H$, and ${\mathopen{}\left|E_G\right|\mathclose{}} = {\mathopen{}\left|E_H\right|\mathclose{}}$.
>
> **Degrees.** A simple graph has no loops. It also has no two edges with the same endpoints. So $\deg(v)$ is the number of vertices adjacent to $v$. By [Definition 6](#def-isomorphism), $f$ sends the vertices adjacent to $v$ in $G$ to vertices adjacent to $f(v)$ in $H$, and every vertex adjacent to $f(v)$ is $f(u)$ for some $u$ adjacent to $v$. Since $f$ is injective, it is a bijection between the two sets of adjacent vertices. So $\deg(f(v)) = \deg(v)$.
>
> **Connected.** Suppose $G$ is connected, and let $a$ and $b$ be vertices of $H$. Let $u$ and $v$ be the vertices of $G$ with $f(u) = a$ and $f(v) = b$. There is a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $u$ to $v$ in $G$. Let its vertices be $u = v_0, v_1, \ldots, v_k = v$. Each two consecutive vertices $v_{j - 1}$ and $v_j$ are adjacent in $G$. So $f(v_{j - 1})$ and $f(v_j)$ are adjacent in $H$. Then $f(v_0), f(v_1), \ldots, f(v_k)$, with the edges joining them, is a walk from $a$ to $b$ in $H$. So $H$ is connected.
>
> The condition in [Definition 6](#def-isomorphism) is an “if and only if”. So the inverse of $f$ is an isomorphism from $H$ to $G$, and the same argument shows that if $H$ is connected, then $G$ is connected.

> **NOTE:**
>
> **Definition 7 (Graph invariant)** A **graph invariant** is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that assigns a value $I(G)$ to each [simple graph](../chapters/graphs.llms.md#def-simple-graph) $G$, and gives every two [isomorphic](#def-isomorphism) [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) the same value [\[10\]](#ref-wikipedia_graph_property):
>
> $$\text{if } G \cong H, \text{ then } I(G) = I(H).
> \tag{5}$$
>
> The value can be a number, a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list), or the answer to a yes-or-no question.

> **NOTE:**
>
> **Example 15 (Four graph invariants, and a label that is not one)**  
>
> [Theorem 1](#thm-isomorphism-invariants) gives four [graph invariants](#def-graph-invariant):
>
> - the number of [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges);
> - the number of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges);
> - the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of [degrees](../chapters/graphs.llms.md#def-degree), in decreasing order;
> - whether the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) is [connected](../chapters/walks.llms.md#def-connected).
>
> The [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of vertices is not a graph invariant. The two networks of [Exercise 3](#exr-same-network) are [isomorphic](#def-isomorphism) graphs ([Solution 3](#sol-same-network)), but the first has a vertex $1$, and the second does not.

> **NOTE:**
>
> **Example 16 (A path and a star with four vertices are not isomorphic)**  
>
> Let $P$ be the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) $a$, $b$, $c$, and $d$ and the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, and ${\mathopen{}\left\{c, d\right\}\mathclose{}}$. Let $S$ be the graph with the vertices $w$, $x$, $y$, and $z$ and the edges ${\mathopen{}\left\{w, x\right\}\mathclose{}}$, ${\mathopen{}\left\{w, y\right\}\mathclose{}}$, and ${\mathopen{}\left\{w, z\right\}\mathclose{}}$. Both have four vertices and three edges.
>
> But $w$ has [degree](../chapters/graphs.llms.md#def-degree) 3 in $S$, and the degrees in $P$ are $1$, $2$, $2$, and $1$. An [isomorphism](#def-isomorphism) $f$ from $P$ to $S$ would need a vertex $v$ of $P$ with $f(v) = w$. Then $v$ would have [the same degree](#thm-isomorphism-invariants) as $w$, which is 3. No vertex of $P$ has degree 3, so $P$ and $S$ are not [isomorphic](#def-isomorphism).

> **NOTE:**
>
> *Remark 1* (Showing that two graphs are isomorphic, or that they are not).
>
> - **[Isomorphic](#def-isomorphism):** to show that two [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) are isomorphic, give an [isomorphism](#def-isomorphism) and check it, as in [Example 12](#exm-same-network).
> - **Not isomorphic:** to show that they are not, find a [graph invariant](#def-graph-invariant) on which they differ, as in [Example 16](#exm-path-or-star).
>
> Trying every [bijection](../chapters/functions-as-relations.llms.md#def-bijective) takes too long: there are already $4! = 24$ bijections between two sets of four [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges).

> **NOTE:**
>
> *Remark 2* (Equal invariants do not make graphs isomorphic).
>
> Two [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) can share some [graph invariants](#def-graph-invariant) and still not be [isomorphic](#def-isomorphism). The cycle graph $C_6$ ([Definition 2](#def-cycle-graph)) and a graph made of two triangles with no edge between them each have six vertices, six edges, and every degree equal to 2. But $C_6$ is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)), and the two triangles are not, so by [Theorem 1](#thm-isomorphism-invariants) they are not isomorphic. When the invariants we check all agree, the graphs may or may not be isomorphic, and only an isomorphism shows that they are.

# 3 Representing graphs

> **NOTE:**
>
> **Exercise 4 (Storing the office graph)** A program can store the office graph ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)) in either of two ways:
>
> - for each vertex, a list of its neighbors ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent));
> - a table with a row and a column for each vertex, and a 1 or a 0 in each of its cells, for “adjacent” or “not adjacent”.
>
> Which way stores fewer entries?

> **NOTE:**
>
> *Solution 4*. The lists of neighbors. The list of $v$ has $\deg(v)$ entries ([Definition: Degree](../chapters/graphs.llms.md#def-degree)), since the office graph is simple ([Example: Simple or not](../chapters/graphs.llms.md#exm-simple-graph)), so the lists have $16$ entries in all, by [Solution](../chapters/graphs.llms.md#sol-degree-sum). The table has $6 \cdot 6 = 36$ cells.

> **NOTE:**
>
> **Definition 8 (Adjacency list)**  
>
> Let $G$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) or a [directed graph](../chapters/graphs.llms.md#def-directed-graph) with no [parallel edges](../chapters/graphs.llms.md#def-parallel-edges). An **adjacency list** of $G$ is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) that gives, for each [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $v$,
>
> - if $G$ is a graph, the [neighbors](../chapters/graphs.llms.md#def-adjacent) of $v$;
> - if $G$ is a directed graph, the vertices $u$ with an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) $(v, u)$ from $v$ to $u$ [\[11\]](#ref-wiktionary_adjacency_list), [\[12\]](#ref-wikipedia_adjacency_list).

> **NOTE:**
>
> **Example 17 (The adjacency list of the office graph)**  
>
> [Table 1](#tbl-office-adjacency-list) is the [adjacency list](#def-adjacency-list) of the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)).
>
> | [Vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ |
> |:---|:--:|:--:|:--:|:--:|:--:|:--:|
> | [Neighbors](../chapters/graphs.llms.md#def-adjacent) | $b, c$ | $a, c, d$ | $a, b, e$ | $b, e, f$ | $c, d, f$ | $d, e$ |
>
> Table 1: The neighbors of each vertex of the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges).
>
> Each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{u, v\right\}\mathclose{}}$ appears twice: $v$ is in the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $u$, and $u$ is in the list of $v$.

> **NOTE:**
>
> **Example 18 (The adjacency list of the web pages)**  
>
> [Table 2](#tbl-web-adjacency-list) is the [adjacency list](#def-adjacency-list) of the [directed graph](../chapters/graphs.llms.md#def-directed-graph) of web pages ([Example: Links between web pages](../chapters/graphs.llms.md#exm-web-links)).
>
> | Page     |    home     |  about  |        blog         | contact |
> |:---------|:-----------:|:-------:|:-------------------:|:-------:|
> | Links to | about, blog | contact | home, blog, contact |  home   |
>
> Table 2: The pages that each page links to.
>
> Each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) appears once, in the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the page where it starts.

> **NOTE:**
>
> **Definition 9 (Adjacency matrix)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)), and list its vertices in a chosen order as $v_1, \ldots, v_n$. The **adjacency matrix** of $G$ is the $n \times n$ [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) $A_G$ whose entry $a_{ij}$ in row $i$ and column $j$ is [\[13\]](#ref-wiktionary_adjacency_matrix), [\[14\]](#ref-wikipedia_adjacency_matrix):
>
> - if $G$ is a graph, the number of edges with endpoints $v_i$ and $v_j$;
> - if $G$ is a directed graph, the number of edges from $v_i$ to $v_j$.
>
> So a loop at $v_i$ adds 1 to the diagonal entry $a_{ii}$.

> **NOTE:**
>
> **Example 19 (The adjacency matrix of the office graph)** With its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $a, b, c, d, e, f$, the [adjacency matrix](#def-adjacency-matrix) of the [office graph](../chapters/graphs.llms.md#exm-office-graph) is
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
> \end{bmatrix}.
> \tag{6}$$
>
> The 1s in row 2 mark the [neighbors](../chapters/graphs.llms.md#def-adjacent) of $b$: $a$, $c$, and $d$.

> **NOTE:**
>
> **Example 20 (Counting parallel edges)** With its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $A, B, C, D$, the bridge [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) of [Example: The graph of the bridges of Königsberg](../chapters/graphs.llms.md#exm-konigsberg) has the [adjacency matrix](#def-adjacency-matrix)
>
> $$\begin{bmatrix}
> 0 & 2 & 2 & 1
> \\
> 2 & 0 & 0 & 1
> \\
> 2 & 0 & 0 & 1
> \\
> 1 & 1 & 1 & 0
> \end{bmatrix}.
> \tag{7}$$
>
> Each 2 counts two [parallel edges](../chapters/graphs.llms.md#def-parallel-edges), between $A$ and $B$ or between $A$ and $C$.

> **NOTE:**
>
> **Example 21 (The adjacency matrix of a directed graph)** With its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order home, about, blog, contact, the [directed graph](../chapters/graphs.llms.md#def-directed-graph) of [Example: Links between web pages](../chapters/graphs.llms.md#exm-web-links) has the [adjacency matrix](#def-adjacency-matrix)
>
> $$\begin{bmatrix}
> 0 & 1 & 1 & 0
> \\
> 0 & 0 & 0 & 1
> \\
> 1 & 0 & 1 & 1
> \\
> 1 & 0 & 0 & 0
> \end{bmatrix}.
> \tag{8}$$
>
> The [matrix of the relation](../chapters/relations.llms.md#def-relation-matrix) “links to” has the same entries ([Remark: Relations and directed graphs](../chapters/graphs.llms.md#rem-relation-digraph-graph)).

> **NOTE:**
>
> **Example 22 (Reading the matrix of the web pages)**  
>
> In the [adjacency matrix](#def-adjacency-matrix) of [Example 21](#exm-web-matrix), the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) are in the order home, about, blog, contact.
>
> - **Row 1, column 3:** the entry is 1, since home links to blog.
> - **Row 3, column 1:** the entry is 1, since blog links to home.
> - **Row 2, column 1:** the entry is 0, since about does not link to home, although home links to about.
> - **Row 3, column 3:** the entry is 1, which is the [loop](../chapters/graphs.llms.md#def-graph-loop) at blog.

> **NOTE:**
>
> *Remark 3* (What the adjacency matrix shows). Let $A_G = ({a_{i j}})$ be the [adjacency matrix](#def-adjacency-matrix) of $G$, with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $v_1, \ldots, v_n$.
>
> - If $G$ is a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), then ${a_{i j}} = {a_{j i}}$ [for all](https://morrison-lab.github.io/mcs/chapters/predicates-quantifiers.html#def-universal-quantifier) $i$ and $j$, since an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) with [endpoints](../chapters/graphs.llms.md#def-graph-vertices-edges) $v_i$ and $v_j$ has endpoints $v_j$ and $v_i$.
> - If $G$ is a graph with no [loops](../chapters/graphs.llms.md#def-graph-loop), then row $i$ adds up to the [degree](../chapters/graphs.llms.md#def-degree) $\deg(v_i)$.
> - If $G$ is a [directed graph](../chapters/graphs.llms.md#def-directed-graph), then row $i$ adds up to the [out-degree](../chapters/graphs.llms.md#def-out-degree) of $v_i$, and column $i$ adds up to the [in-degree](../chapters/graphs.llms.md#def-in-degree).

> **NOTE:**
>
> *Remark 4* (Another way to count loops in the matrix). Let ${a_{i j}}$ be the entries of the [adjacency matrix](#def-adjacency-matrix) of a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $v_1, \ldots, v_n$. A [loop](../chapters/graphs.llms.md#def-graph-loop) at $v_i$ adds 1 to the diagonal entry ${a_{i i}}$, but it adds 2 to the [degree](../chapters/graphs.llms.md#def-degree) of $v_i$. So in a graph with loops, some rows do not add up to the degrees. Some books put 2 on the diagonal for each loop [\[14\]](#ref-wikipedia_adjacency_matrix), which makes every row add up to the degree.

> **NOTE:**
>
> *Remark 5* (Choosing an adjacency list or an adjacency matrix). Let $G = (V, E)$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with $n$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges), no [loops](../chapters/graphs.llms.md#def-graph-loop), and no [parallel edges](../chapters/graphs.llms.md#def-parallel-edges). Its [adjacency list](#def-adjacency-list) has $2 {\mathopen{}\left|E\right|\mathclose{}}$ entries, by [Theorem: The handshake theorem](../chapters/graphs.llms.md#thm-handshake), and its [adjacency matrix](#def-adjacency-matrix) has $n^2$ entries.
>
> - When there are few [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), as in [Exercise 4](#exr-list-or-table), the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) is shorter.
> - When most of the possible edges are there, the [matrix](https://morrison-lab.github.io/lads/linear-algebra-matrices.html#def-matrix) is about as long as the list, and a single entry of the matrix says whether two vertices are [adjacent](../chapters/graphs.llms.md#def-adjacent).

# Definitions on this page

- [Definition 1 (Complete graph)](#def-complete-graph)
- [Definition 2 (Cycle graph)](#def-cycle-graph)
- [Definition 3 (Bipartite graph)](#def-bipartite)
- [Definition 4 (Subgraph)](#def-subgraph)
- [Definition 5 (Induced subgraph)](#def-induced-subgraph)
- [Definition 6 (Graph isomorphism)](#def-isomorphism)
- [Definition 7 (Graph invariant)](#def-graph-invariant)
- [Definition 8 (Adjacency list)](#def-adjacency-list)
- [Definition 9 (Adjacency matrix)](#def-adjacency-matrix)

# References

\[1\]

Wikipedia contributors, “Complete graph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Complete_graph>

\[2\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[3\]

L. Sangha, “Discrete math (full course), math 51, santa clara university.” YouTube playlist, 2024. Available: <https://www.youtube.com/playlist?list=PLShth7hrtLHOsT1pv0cvxP00rq1m6vETw>

\[4\]

Wikipedia contributors, “Cycle graph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cycle_graph>

\[5\]

Wikipedia contributors, “Bipartite graph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Bipartite_graph>

\[6\]

Wikipedia contributors, “Hypercube graph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Hypercube_graph>

\[7\]

Wiktionary contributors, “Induced subgraph — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/induced_subgraph>

\[8\]

Wikipedia contributors, “Induced subgraph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Induced_subgraph>

\[9\]

Wikipedia contributors, “Graph isomorphism — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Graph_isomorphism>

\[10\]

Wikipedia contributors, “Graph property — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Graph_property>

\[11\]

Wiktionary contributors, “Adjacency list — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/adjacency_list>

\[12\]

Wikipedia contributors, “Adjacency list — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Adjacency_list>

\[13\]

Wiktionary contributors, “Adjacency matrix — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/adjacency_matrix>

\[14\]

Wikipedia contributors, “Adjacency matrix — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Adjacency_matrix>

Back to top
