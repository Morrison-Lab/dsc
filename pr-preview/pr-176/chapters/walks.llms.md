# Walks and Connected Graphs

Code

Walks, trails, paths, circuits and cycles, counting walks, and connected graphs

Published

Last modified: 2026-12-31 15:01:22 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on graphs:
>
> - walks (which the notes call paths), circuits and cycles, connected graphs and connected components, and strongly connected directed graphs;
> - counting walks with the powers of the adjacency matrix, proved by induction on the length.
>
> Weakly connected directed graphs are added here. The examples, the exercises and the other proofs are new.

# 1 Walks, trails and paths

> **NOTE:**
>
> **Exercise 1 (A route through every computer)** In the office of [Exercise: Computers and cables](../chapters/graphs.llms.md#exr-office-cables), a message passes from computer to computer along cables. Give a route for a message that starts at $a$, ends at $f$, and passes through every computer exactly once.

> **NOTE:**
>
> *Solution 1*. One route is $a, c, b, d, e, f$. Each two computers next to each other in it are joined by a cable: ${\mathopen{}\left\{a, c\right\}\mathclose{}}$, ${\mathopen{}\left\{c, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, d\right\}\mathclose{}}$, ${\mathopen{}\left\{d, e\right\}\mathclose{}}$ and ${\mathopen{}\left\{e, f\right\}\mathclose{}}$ are all edges in [Figure](../chapters/graphs.llms.md#fig-office). Another is $a, b, c, e, d, f$.

> **NOTE:**
>
> **Definition 1 (Walk)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) and let $n \ge 0$ be an integer. A **[walk](https://en.wiktionary.org/wiki/walk)** of length $n$ from a vertex $u$ to a vertex $v$ [\[1\]](#ref-wikipedia_path_graph_theory) is a sequence
>
> $$v_0, e_1, v_1, e_2, v_2, \ldots, e_n, v_n$$
>
> of vertices $v_i$ and edges $e_i$, with $v_0 = u$ and $v_n = v$, such that the endpoints of each edge $e_i$ are $v_{i - 1}$ and $v_i$. The *length* $n$ is the number of edges in the sequence, counted with repeats. In a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)), each edge $e_i$ must go from $v_{i - 1}$ to $v_i$.

> **NOTE:**
>
> **Example 1 (A walk in the office graph)** In a simple graph ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)), the vertices of a walk ([Definition 1](#def-walk)) name its edges, so we write the walk as its list of vertices. In the office graph ([Figure](../chapters/graphs.llms.md#fig-office)),
>
> $$a, b, c, a, b, d$$
>
> is a walk of length 5 from $a$ to $d$, along the edges ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, ${\mathopen{}\left\{c, a\right\}\mathclose{}}$, ${\mathopen{}\left\{a, b\right\}\mathclose{}}$ and ${\mathopen{}\left\{b, d\right\}\mathclose{}}$. It uses the edge ${\mathopen{}\left\{a, b\right\}\mathclose{}}$ twice. A single vertex, such as $a$, is a walk of length 0 from $a$ to $a$.

> **NOTE:**
>
> **Example 2 (Drawing a walk)** [Figure 1](#fig-office-walk) draws the [walk](#def-walk) $a, b, c, a, b, d$ of [Example 1](#exm-walk). Its first and fourth [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) are the same edge.
>
> [![The office graph: a on the left, b and d along the top, c and e along the bottom, and f on the right. Thick numbered lines mark the steps of the walk: 1 from a to b, 2 from b to c, 3 from c to a, 4 from a to b again, and 5 from b to d. The line from a to b carries both 1 and 4.](../images/graphs-office-walk.svg)](../images/graphs-office-walk.svg "Figure 1: The walk a, b, c, a, b, d in the office graph. The number on each thick edge is its place in the walk, and the edge {\mathopen{}\left\{a, b\right\}\mathclose{}} has two numbers.")
>
> Figure 1: The [walk](#def-walk) $a, b, c, a, b, d$ in the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges). The number on each thick [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) is its place in the walk, and the edge ${\mathopen{}\left\{a, b\right\}\mathclose{}}$ has two numbers.

> **NOTE:**
>
> **Definition 2 (Trail)** A **[trail](https://en.wiktionary.org/wiki/trail)** [\[1\]](#ref-wikipedia_path_graph_theory) is a walk ([Definition 1](#def-walk)) whose edges $e_1, \ldots, e_n$ are all different.

> **NOTE:**
>
> **Definition 3 (Path)** A **[path](https://en.wiktionary.org/wiki/path)** [\[1\]](#ref-wikipedia_path_graph_theory) is a walk ([Definition 1](#def-walk)) whose vertices $v_0, \ldots, v_n$ are all different.

> **NOTE:**
>
> **Example 3 (Walks, trails and paths)** Take three [walks](#def-walk) in the [office](../chapters/graphs.llms.md#exm-office-graph) [graph](../chapters/graphs.llms.md#def-graph-vertices-edges).
>
> - $a, b, c, a, b, d$ is not a [trail](#def-trail), since it uses the [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{a, b\right\}\mathclose{}}$ twice.
> - $b, c, a, b, d$ is a trail, since its four edges ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, ${\mathopen{}\left\{c, a\right\}\mathclose{}}$, ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, and ${\mathopen{}\left\{b, d\right\}\mathclose{}}$ are all different. It is not a [path](#def-graph-path), since it visits the [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $b$ twice.
> - $a, c, e, f$ is a path of length 3 from $a$ to $f$.

> **NOTE:**
>
> **Example 4 (Drawing a trail and a path)** [Figure 2](#fig-office-trail-path) draws the [trail](#def-trail) $b, c, a, b, d$ and the [path](#def-graph-path) $a, c, e, f$ of [Example 3](#exm-trail-path).
>
> [![Two copies of the office graph, with a on the left, b and d along the top, c and e along the bottom, and f on the right. In the left copy, labeled trail, not a path, thick numbered lines go 1 from b to c, 2 from c to a, 3 from a to b, and 4 from b to d, so they meet b twice. In the right copy, labeled path, they go 1 from a to c, 2 from c to e, and 3 from e to f, and meet each point at most once.](../images/graphs-office-trail-path.svg)](../images/graphs-office-trail-path.svg "Figure 2: Two walks in the office graph, with their edges numbered in order. Left: b, c, a, b, d is a trail that visits b twice. Right: a, c, e, f is a path.")
>
> Figure 2: Two [walks](#def-walk) in the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with their [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) numbered in order. Left: $b, c, a, b, d$ is a [trail](#def-trail) that visits $b$ twice. Right: $a, c, e, f$ is a [path](#def-graph-path).

> **NOTE:**
>
> **Exercise 2 (Paths and trails)** Explain why every [path](#def-graph-path) is a [trail](#def-trail).

> **NOTE:**
>
> *Solution 2*. Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a [path](#def-graph-path), and suppose, for [contradiction](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction), that it is not a [trail](#def-trail). Then two of its [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) are the same edge: $e_i = e_j$ for some $i < j$. The [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $v_j$ is an [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges) of $e_j$, so it is an endpoint of $e_i$, and $v_j$ is $v_{i - 1}$ or $v_i$. But the vertices of a path are all different, and $j$ is neither $i - 1$ nor $i$. So every path is a trail.

> **NOTE:**
>
> **Definition 4 (Circuit)** A **[circuit](https://en.wiktionary.org/wiki/circuit)** [\[2\]](#ref-wikipedia_cycle_graph_theory) is a trail ([Definition 2](#def-trail)) of length at least 1 that starts and ends at the same vertex.

> **NOTE:**
>
> **Definition 5 (Cycle)** A **[cycle](https://en.wiktionary.org/wiki/cycle)** [\[2\]](#ref-wikipedia_cycle_graph_theory) is a circuit ([Definition 4](#def-circuit)) $v_0, e_1, v_1, \ldots, e_n, v_n$ whose vertices $v_0, v_1, \ldots, v_{n - 1}$ are all different. Its only repeated vertex is $v_n = v_0$.

> **NOTE:**
>
> Luvreet Sangha defines cycles in a graph in [7.1.3 Cycles in Graphs](https://www.youtube.com/watch?v=glSDTpnO0Io) (4 min) [\[3\]](#ref-sangha2024discrete).
>
> Luvreet Sangha defines paths in a graph in [7.1.4 Paths in Graphs](https://www.youtube.com/watch?v=X55RMufx-Ds) (8 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> *Remark 1* (Why cycle graphs are called that). In a cycle graph $C_n$ ([Definition: Cycle graph](../chapters/special-graphs.llms.md#def-cycle-graph)), the walk $v_1, v_2, \ldots, v_n, v_1$ is a cycle ([Definition 5](#def-graph-cycle)) that contains every vertex, which gives the graph its name.

> **NOTE:**
>
> **Example 5 (Three triangles in a row)** [Figure 3](#fig-triangles) draws a [simple graph](../chapters/graphs.llms.md#def-simple-graph) $T$ made of three triangles in a row. The first two triangles share the [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) 3, and the last two share the vertex 5.
>
> [![Seven points numbered 1 to 7 forming three triangles in a row: triangle 1, 2, 3 on the left, triangle 3, 4, 5 in the middle, and triangle 5, 6, 7 on the right. The middle triangle shares the point 3 with the left triangle and the point 5 with the right triangle.](../images/graphs-triangles.svg)](../images/graphs-triangles.svg "Figure 3: The graph T: three triangles in a row.")
>
> Figure 3: The [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $T$: three triangles in a row.

> **NOTE:**
>
> **Example 6 (Circuits and cycles in three triangles)** Take two [circuits](#def-circuit) in the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $T$ of [Figure 3](#fig-triangles).
>
> - $1, 2, 3, 1$ is a [cycle](#def-graph-cycle) of length 3.
> - $3, 4, 5, 6, 7, 5, 3$ is a circuit of length 6, since its six [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) are all different. It is not a cycle, since it visits $5$ twice before it comes back to $3$.
>
> In the [office](../chapters/graphs.llms.md#exm-office-graph) graph, $b, d, f, e, c, b$ is a cycle of length 5.

> **NOTE:**
>
> **Example 7 (Drawing a cycle and a circuit)** [Figure 4](#fig-circuit-cycle) draws the [cycle](#def-graph-cycle) and the [circuit](#def-circuit) of [Example 6](#exm-triangles). Following the numbers in the right drawing, the circuit comes to $5$ after its second [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) and again after its fifth, so it is not a cycle.
>
> [![Two copies of the graph of three triangles in a row, 1, 2, 3 on the left, 3, 4, 5 in the middle and 5, 6, 7 on the right. In the left copy, labeled cycle, thick numbered lines go 1 from 1 to 2, 2 from 2 to 3, and 3 from 3 back to 1. In the right copy, labeled circuit, not a cycle, they go 1 from 3 to 4, 2 from 4 to 5, 3 from 5 to 6, 4 from 6 to 7, 5 from 7 back to 5, and 6 from 5 back to 3.](../images/graphs-triangles-cycle-circuit.svg)](../images/graphs-triangles-cycle-circuit.svg "Figure 4: Two circuits in the graph T of three triangles in a row, with their edges numbered in order. Left: 1, 2, 3, 1 is a cycle. Right: 3, 4, 5, 6, 7, 5, 3 is not a cycle, since it visits 5 twice.")
>
> Figure 4: Two [circuits](#def-circuit) in the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $T$ of three triangles in a row, with their [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) numbered in order. Left: $1, 2, 3, 1$ is a [cycle](#def-graph-cycle). Right: $3, 4, 5, 6, 7, 5, 3$ is not a cycle, since it visits $5$ twice.

> **NOTE:**
>
> *Remark 2* (Other names for walks). Books do not agree on these names. Some, including Kameron Decker Harris’s notes for this course, call a walk ([Definition 1](#def-walk)) a “path”, call a trail ([Definition 2](#def-trail)) a “simple path”, and call a closed walk of positive length a circuit. Others call a cycle ([Definition 5](#def-graph-cycle)) a “simple circuit”. When you read about graphs elsewhere, check which definitions the author uses.

> **NOTE:**
>
> **Theorem 1 (A shortest walk is a path)** Let $u$ and $v$ be vertices of a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)). If there is a walk ([Definition 1](#def-walk)) from $u$ to $v$, then every walk from $u$ to $v$ of the smallest possible length is a path ([Definition 3](#def-graph-path)). In particular, there is then a path from $u$ to $v$.

> **NOTE:**
>
> *Proof*. The lengths of the walks from $u$ to $v$, each plus 1, form a nonempty set of positive integers, so that set has a smallest element ([Remark 5 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#rem-well-ordering)), and subtracting 1 from it gives the smallest length of a walk from $u$ to $v$. Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a walk from $u$ to $v$ of that smallest length $n$.
>
> Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that it is not a path. Then $v_i = v_j$ for some $i < j$. Leaving out the part between them gives the sequence
>
> $$v_0, e_1, \ldots, e_i, v_i, e_{j + 1}, v_{j + 1}, \ldots, e_n, v_n,$$
>
> which is still a walk from $u$ to $v$, since the edge $e_{j + 1}$ joins $v_j = v_i$ to $v_{j + 1}$ (in a directed graph, it goes from $v_i$ to $v_{j + 1}$). When $j = n$, the sequence ends at $v_i = v_n = v$. Its length is $n - (j - i) < n$, which contradicts the choice of $n$. So the walk is a path.

> **NOTE:**
>
> **Theorem 2 (The number of walks of a given length is an entry of a power of the adjacency matrix )**  
>
> Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) with vertices $v_1, \ldots, v_n$ and adjacency matrix $A_G$ ([Definition: Adjacency matrix](../chapters/special-graphs.llms.md#def-adjacency-matrix)). For every integer $r \ge 1$, the entry in row $i$ and column $j$ of the power $A_G^r$ ([Definition 2 in Special Matrices (Linear Algebra for Data Science)](https://morrison-lab.github.io/lads/linear-algebra-special-matrices.html#def-matrix-power)) is the number of walks ([Definition 1](#def-walk)) of length $r$ from $v_i$ to $v_j$.

> **NOTE:**
>
> *Proof*. Write $(M)_{ij}$ for the entry in row $i$ and column $j$ of a matrix $M$, and $a_{ij} = (A_G)_{ij}$. We use induction ([Definition 1 in Mathematical Induction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) on $r$.
>
> **Base case.** A walk of length 1 from $v_i$ to $v_j$ is a sequence $v_i, g, v_j$, where $g$ is an edge with endpoints $v_i$ and $v_j$ (from $v_i$ to $v_j$, in a directed graph). There is one such walk for each such edge, so there are $a_{ij}$ of them, by [Definition: Adjacency matrix](../chapters/special-graphs.llms.md#def-adjacency-matrix). A loop $g$ at $v_i$ gives one walk $v_i, g, v_i$, and adds 1 to $a_{ii}$.

> **NOTE:**
>
> *Proof* (continued). **Inductive step.** Suppose that $(A_G^r)_{ik}$ is the number of walks of length $r$ from $v_i$ to $v_k$, for all $i$ and $k$. Every walk of length $r + 1$ from $v_i$ to $v_j$ is a walk of length $r$ from $v_i$ to some vertex $v_k$, followed by an edge from $v_k$ to $v_j$ and the vertex $v_j$. Sort these walks by the vertex $v_k$ just before the last edge. For each $k$, a walk is made by choosing one of the $(A_G^r)_{ik}$ walks to $v_k$ and one of the $a_{kj}$ edges, and different choices give different walks, so there are $(A_G^r)_{ik} \, a_{kj}$ walks with that $v_k$.

> **NOTE:**
>
> *Proof* (continued). Adding over $k$, and using the definition of the matrix product ([Definition 1 in Matrix Multiplication (Linear Algebra for Data Science)](https://morrison-lab.github.io/lads/linear-algebra-matrix-multiplication.html#def-matrix-mult)), the number of walks of length $r + 1$ from $v_i$ to $v_j$ is
>
> $$\sum_{k = 1}^{n} (A_G^r)_{ik} \, a_{kj} = (A_G^r A_G)_{ij} = (A_G^{r + 1})_{ij}.$$
>
> By induction, the statement holds for every $r \ge 1$.

> **NOTE:**
>
> **Example 8 (Walks in the office graph)** Let $A_G$ be the [adjacency matrix](../chapters/special-graphs.llms.md#def-adjacency-matrix) of the [office](../chapters/graphs.llms.md#exm-office-graph) [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $a, b, c, d, e, f$. The square $A_G^2$ [counts](#thm-count-walks) the [walks](#def-walk) of length 2:
>
> $$A_G^2 =
> \begin{bmatrix}
> 2 & 1 & 1 & 1 & 1 & 0
> \\
> 1 & 3 & 1 & 0 & 2 & 1
> \\
> 1 & 1 & 3 & 2 & 0 & 1
> \\
> 1 & 0 & 2 & 3 & 1 & 1
> \\
> 1 & 2 & 0 & 1 & 3 & 1
> \\
> 0 & 1 & 1 & 1 & 1 & 2
> \end{bmatrix}.
> \tag{1}$$

> **NOTE:**
>
> **Example 9 (Walks of length 2)** [Equation 1](#eq-office-matrix-square) is $A_G^2$, the square of the [adjacency matrix](../chapters/special-graphs.llms.md#def-adjacency-matrix) of the [office](../chapters/graphs.llms.md#exm-office-graph) [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $a, b, c, d, e, f$. The entry in row 2 and column 5 is 2, which [counts](#thm-count-walks) the [walks](#def-walk) $b, c, e$ and $b, d, e$ from $b$ to $e$.
>
> The diagonal entries of $A_G^2$, $2, 3, 3, 3, 3, 2$, are the [degrees](../chapters/graphs.llms.md#def-degree) of $a, b, c, d, e, f$. The office graph is a [simple graph](../chapters/graphs.llms.md#def-simple-graph), so a walk of length 2 from a vertex $v$ back to $v$ goes out to a [neighbor](../chapters/graphs.llms.md#def-adjacent) and comes back along the same [edge](../chapters/graphs.llms.md#def-graph-vertices-edges). There is one such walk for each neighbor of $v$.

> **NOTE:**
>
> **Example 10 (Walks of length 3)** Let $A_G$ be the [adjacency matrix](../chapters/special-graphs.llms.md#def-adjacency-matrix) of the [office](../chapters/graphs.llms.md#exm-office-graph) [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the order $a, b, c, d, e, f$. Row 1 of $A_G^2$, in [Equation 1](#eq-office-matrix-square), is $2, 1, 1, 1, 1, 0$. Column 6 of $A_G$ is $0, 0, 0, 1, 1, 0$, since the [neighbors](../chapters/graphs.llms.md#def-adjacent) of $f$ are $d$ and $e$. So the entry of $A_G^3 = A_G^2 A_G$ in row 1 and column 6 is
>
> $$2 \cdot 0 + 1 \cdot 0 + 1 \cdot 0 + 1 \cdot 1 + 1 \cdot 1 + 0 \cdot 0 = 2.
> \tag{2}$$
>
> It [counts](#thm-count-walks) the [walks](#def-walk) of length 3 from $a$ to $f$: they are $a, b, d, f$ and $a, c, e, f$.

# 2 Connected graphs

> **NOTE:**
>
> **Exercise 3 (Two cut cables)** The cables ${\mathopen{}\left\{b, d\right\}\mathclose{}}$ and ${\mathopen{}\left\{c, e\right\}\mathclose{}}$ of the office ([Exercise: Computers and cables](../chapters/graphs.llms.md#exr-office-cables)) are cut. [Figure 5](#fig-office-cut) draws the graph $H$ of the cables that are left. Is there still a walk ([Definition 1](#def-walk)) from $a$ to $f$ in $H$?
>
> [![The six points a to f of the office graph with only six lines left: a to b, a to c and b to c form a triangle on the left, and d to e, d to f and e to f form a triangle on the right. No line joins the two triangles.](../images/graphs-office-cut.png)](../images/graphs-office-cut.png "Figure 5: The graph H: the office graph without the edges {\mathopen{}\left\{b, d\right\}\mathclose{}} and {\mathopen{}\left\{c, e\right\}\mathclose{}}.")
>
> Figure 5: The graph $H$: the office graph without the edges ${\mathopen{}\left\{b, d\right\}\mathclose{}}$ and ${\mathopen{}\left\{c, e\right\}\mathclose{}}$.

> **NOTE:**
>
> *Solution 3*. No. Every edge of $H$ that has an endpoint in ${\mathopen{}\left\{a, b, c\right\}\mathclose{}}$ has both endpoints in ${\mathopen{}\left\{a, b, c\right\}\mathclose{}}$. So a walk that starts at $a$ stays in ${\mathopen{}\left\{a, b, c\right\}\mathclose{}}$: by induction on $i$ ([Definition 1 in Mathematical Induction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)), each vertex $v_i$ of the walk is in ${\mathopen{}\left\{a, b, c\right\}\mathclose{}}$. Since $f$ is not in that set, no walk from $a$ ends at $f$.

> **NOTE:**
>
> **Definition 6 (Connected graph)** A graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is **connected** [\[4\]](#ref-wikipedia_connectivity_graph_theory) if there is a walk ([Definition 1](#def-walk)) from $u$ to $v$ for every two vertices $u$ and $v$.

> **NOTE:**
>
> Luvreet Sangha defines connected graphs in [7.1.5 Connected Graphs](https://www.youtube.com/watch?v=DfkJNEEqrxI) (7 min) [\[3\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 11 (Connected or not)** The office graph ([Example: The office graph](../chapters/graphs.llms.md#exm-office-graph)) is connected ([Definition 6](#def-connected)). The walks
>
> $$a, b \qquad a, c \qquad a, b, d \qquad a, c, e \qquad a, b, d, f$$
>
> go from $a$ to each other vertex. For two vertices $u$ and $v$, reading the walk from $a$ to $u$ backward and then following the walk from $a$ to $v$ gives a walk from $u$ to $v$.
>
> The graph $H$ of [Exercise 3](#exr-cut-cables) is not connected, since it has no walk from $a$ to $f$.
>
> By [Theorem 1](#thm-walk-path), a graph is connected exactly when there is a path ([Definition 3](#def-graph-path)) between every two vertices.

> **NOTE:**
>
> **Definition 7 (Connected component)** A **[connected component](https://en.wiktionary.org/wiki/connected_component)** of a graph $G$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) [\[5\]](#ref-wikipedia_component_graph_theory) is a connected ([Definition 6](#def-connected)) subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ that is not a subgraph of any other connected subgraph of $G$.

> **NOTE:**
>
> **Example 12 (The components of the cut office)** The [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $H$ of [Exercise 3](#exr-cut-cables), drawn in [Figure 5](#fig-office-cut), has two [connected components](#def-connected-component): the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) $a, b, c$ with the three [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) among them, and $d, e, f$ with the three edges among them.
>
> Each is [connected](#def-connected), and has every edge of $H$ between its vertices. A connected [subgraph](../chapters/special-graphs.llms.md#def-subgraph) of $H$ with $a$ and one of $d, e, f$ would have a [walk](#def-walk) from $a$ to that vertex, but [every walk from](#sol-cut-cables) $a$ in $H$ stays in ${\mathopen{}\left\{a, b, c\right\}\mathclose{}}$. For the same reason, no connected subgraph has $d$ and one of $a, b, c$.
>
> The office graph is connected, so its one connected component is itself.

> **NOTE:**
>
> **Definition 8 (Strongly connected directed graph)** A directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) is **strongly connected** [\[6\]](#ref-wikipedia_strongly_connected_component) if there is a walk ([Definition 1](#def-walk)) from $u$ to $v$ for every two vertices $u$ and $v$, where each edge of a walk is followed from its start to its end.

> **NOTE:**
>
> **Example 13 (Following the links)** The directed graph of [Example: Links between web pages](../chapters/graphs.llms.md#exm-web-links) is strongly connected ([Definition 8](#def-strongly-connected)). The walk home, about, contact, home goes from home to about and to contact and back, and the edges $(\text{home}, \text{blog})$ and $(\text{blog}, \text{home})$ join home and blog both ways. So there is a walk from every page to home, and from home to every page, and following one walk after the other goes from any page to any other.
>
> If the contact page lost its link to home, the graph would not be strongly connected: no edge would start at contact, so there would be no walk from contact to any other page.

> **NOTE:**
>
> **Example 14 (Drawing a walk through every page)**  
>
> [Figure 6](#fig-web-walk) joins the [walks](#def-walk) of [Example 13](#exm-strongly-connected) into one walk that visits every page and ends where it starts. To get from any page to any other, follow the thick [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) in order, and go from edge 5 back to edge 1.
>
> [![The links between four pages: home at the top left, about at the top right, blog at the bottom left and contact at the bottom right. Thick numbered arrows go 1 from home to about, 2 from about to contact, 3 from contact to home, 4 from home to blog, and 5 from blog to home. Thin arrows go from blog to itself and from blog to contact.](../images/graphs-web-walk.svg)](../images/graphs-web-walk.svg "Figure 6: A strongly connected directed graph, the links between the pages of a website. The thick edges, numbered in order, form the walk home, about, contact, home, blog, home.")
>
> Figure 6: A [strongly connected directed graph](#def-strongly-connected), the links between the pages of a website. The thick [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), numbered in order, form the [walk](#def-walk) home, about, contact, home, blog, home.

> **NOTE:**
>
> **Definition 9 (Weakly connected directed graph)** A directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) is **weakly connected** if the graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) with the same vertices and edges, in which each edge has the same two endpoints but no direction, is connected ([Definition 6](#def-connected)).

> **NOTE:**
>
> **Example 15 (The steps of a software project)** A project moves between four steps: plan, code, test, and ship. The [directed graph](../chapters/graphs.llms.md#def-directed-graph) with these steps as [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) has the four [edges](../chapters/graphs.llms.md#def-graph-vertices-edges)
>
> $$(\text{plan}, \text{code}), \quad (\text{code}, \text{test}), \quad (\text{test}, \text{code}), \quad (\text{test}, \text{ship}).
> \tag{3}$$
>
> After testing, the team either fixes the code or ships, so two edges start at test.
>
> The directed graph is [weakly connected](#def-weakly-connected): when we ignore the directions, the part of the [walk](#def-walk) $\text{plan}, \text{code}, \text{test}, \text{ship}$ between any two vertices is a walk from one to the other, and its reverse is a walk back.

> **NOTE:**
>
> **Example 16 (Drawing the steps of a software project)** [Figure 7](#fig-project-steps) draws the [directed graph](../chapters/graphs.llms.md#def-directed-graph) of [Example 15](#exm-weakly-connected). Arrows go both ways between code and test, but no arrow leads back from ship. So there is no [walk](#def-walk) from ship to any other step, and the directed graph is not [strongly connected](#def-strongly-connected).
>
> [![Four vertices in a row: plan, code, test, and ship. One arrow goes from plan to code, one from code to test, one back from test to code, and one from test to ship.](../images/graphs-project-steps.svg)](../images/graphs-project-steps.svg "Figure 7: A directed graph that is weakly connected but not strongly connected.")
>
> Figure 7: A [directed graph](../chapters/graphs.llms.md#def-directed-graph) that is [weakly connected](#def-weakly-connected) but not [strongly connected](#def-strongly-connected).

# Definitions on this page

- [Definition 1 (Walk)](#def-walk)
- [Definition 2 (Trail)](#def-trail)
- [Definition 3 (Path)](#def-graph-path)
- [Definition 4 (Circuit)](#def-circuit)
- [Definition 5 (Cycle)](#def-graph-cycle)
- [Definition 6 (Connected graph)](#def-connected)
- [Definition 7 (Connected component)](#def-connected-component)
- [Definition 8 (Strongly connected directed graph)](#def-strongly-connected)
- [Definition 9 (Weakly connected directed graph)](#def-weakly-connected)

# References

\[1\]

Wikipedia contributors, “Path (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Path_(graph_theory)>

\[2\]

Wikipedia contributors, “Cycle (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Cycle_(graph_theory)>

\[3\]

L. Sangha, “Discrete math (full course), math 51, santa clara university.” YouTube playlist, 2024. Available: <https://www.youtube.com/playlist?list=PLShth7hrtLHOsT1pv0cvxP00rq1m6vETw>

\[4\]

Wikipedia contributors, “Connectivity (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Connectivity_(graph_theory)>

\[5\]

Wikipedia contributors, “Component (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Component_(graph_theory)>

\[6\]

Wikipedia contributors, “Strongly connected component — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Strongly_connected_component>

Back to top
