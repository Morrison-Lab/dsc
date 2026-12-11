# Trees and Forests

Code

Trees as connected graphs with no cycles, the unique path between two vertices, and forests

Published

Last modified: 2026-12-10 19:09:46 (PST)

> **NOTE:**
>
> The topics of the Trees pages follow the course calendar, and their order follows Kameron Decker Harris’s Fall 2026 lecture notes on trees. These on this page come from those notes:
>
> - a tree as a connected graph with no cycles (the notes say no simple circuits), and a forest, whose connected components are trees;
> - the theorem that a graph is a tree if and only if there is exactly one path between every two of its vertices.
>
> In the notes a forest is not connected; here a forest is any graph with no cycles, so a tree is a forest too. The proofs, the examples and the exercises are new.

# 1 Trees and forests

> **NOTE:**
>
> **Exercise 1 (Pipes between houses)** Seven houses, named $p$, $q$, $r$, $s$, $t$, $u$ and $w$, share a water system. A pipe joins the two houses in each of these six pairs:
>
> $${\mathopen{}\left\{p, q\right\}\mathclose{}}, {\mathopen{}\left\{q, r\right\}\mathclose{}}, {\mathopen{}\left\{q, s\right\}\mathclose{}}, {\mathopen{}\left\{s, t\right\}\mathclose{}}, {\mathopen{}\left\{t, u\right\}\mathclose{}}, {\mathopen{}\left\{t, w\right\}\mathclose{}}.$$
>
> [Figure 1](#fig-pipes) draws them. How many routes are there from house $r$ to house $w$ that go along pipes and visit no house twice?
>
> [![Seven points joined by six lines. On the left, p and r are each joined to q. In the middle, q is joined to s, and s is joined to t. On the right, t is joined to u and to w.](../images/trees-pipes.png)](../images/trees-pipes.png "Figure 1: The houses and pipes of Exercise 1.")
>
> Figure 1: The houses and pipes of [Exercise 1](#exr-pipes).

> **NOTE:**
>
> *Solution 1*. One: the route $r, q, s, t, w$. A route from $r$ starts along the only pipe at $r$, to $q$. From $q$, the pipes lead to $p$, $r$ and $s$. The route cannot go back to $r$, and if it goes to $p$ it cannot go on, since the only pipe at $p$ leads back to $q$. So it goes to $s$, and from $s$ along its only other pipe to $t$. From $t$, the pipe to $u$ leads to a house with no other pipe, so the route takes the pipe to $w$.

> **NOTE:**
>
> **Lemma 1 (A vertex of degree 1 is on no cycle)** Let $v$ be a vertex of degree 1 ([Definition: Degree](../chapters/graphs.llms.md#def-degree)) of a graph $G$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)), and let $H$ be the subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ left when $v$ and its one edge are taken out. Then every cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)) of $G$ is a cycle of $H$.
>
> So if taking out vertices of degree 1, one at a time, each of degree 1 in the graph left at that point, ends with a graph that has no edges, then $G$ has no cycles.

> **NOTE:**
>
> *Proof*. Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a cycle of $G$, with $v_n = v_0$. Each of its vertices has degree at least 2. If $n = 1$, then $e_1$ is a loop ([Definition: Loop](../chapters/graphs.llms.md#def-graph-loop)) at $v_0$, which counts twice in $\deg(v_0)$. If $n \ge 2$, then each $v_i$ is an endpoint of two edges of the cycle, the edge just before it and the edge just after it (for $v_0$, these are $e_n$ and $e_1$), and these two edges are different, since a cycle is a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)). So $v$ is not on the cycle. The edge of $v$ is not on the cycle either, since every edge of the cycle has its endpoints on the cycle. So the cycle is a cycle of $H$.
>
> For the second statement, each step keeps every cycle, so a cycle of $G$ would be a cycle of the last graph, which has no edges and so no cycles.

> **NOTE:**
>
> **Definition 1 (Tree)** A **[tree](https://en.wiktionary.org/wiki/tree)** ([Wikipedia contributors 2026](#ref-wikipedia_tree_graph_theory)) is a connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) with no cycles ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)).

> **NOTE:**
>
> **Example 1 (The pipes form a tree)** The houses and pipes of [Exercise 1](#exr-pipes) form a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) $P$, with vertex set ${\mathopen{}\left\{p, q, r, s, t, u, w\right\}\mathclose{}}$ and the six edges listed there. $P$ is a tree ([Definition 1](#def-tree)).
>
> - It is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)). The walks $q, p$ and $q, r$ and $q, s$ and $q, s, t$ and $q, s, t, u$ and $q, s, t, w$ go from $q$ to every other vertex, and reading one of them backward and then following another gives a walk between any two vertices.
> - It has no cycles, by [Lemma 1](#lem-degree-one). Take out $p$, $r$, $u$ and $w$, which have degree 1. Then $q$ and $t$ have degree 1; take out $q$. Then $t$ has degree 1; take it out. What is left is the vertex $s$ with no edges.

> **NOTE:**
>
> **Example 2 (Trees and graphs that are not trees)** In [Figure 2](#fig-trees-or-not):
>
> - $T$ is a tree ([Definition 1](#def-tree)). It is connected, since $b$ is adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) to $a$, $c$ and $d$, and $d$ to $e$. Taking out $a$, $c$ and $e$, then $b$, leaves $d$ with no edges, so $T$ has no cycles, by [Lemma 1](#lem-degree-one).
> - $H$ is not a tree, since $b, c, d, b$ is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)).
> - $F$ is not a tree, since it is not connected: no edge has $a$ as an endpoint, so there is no walk from $a$ to $b$.
>
> [![Three graphs side by side, each with labeled points. T: b is joined to a, c and d, and d is joined to e. H: b is joined to a, c and d, c is joined to d, and d is joined to e, so b, c and d form a triangle. F: eight points. In F, a and b are joined to nothing, c is joined to d, and e is joined to f, g and h.](../images/trees-or-not.png)](../images/trees-or-not.png "Figure 2: A tree T and two graphs, H and F, that are not trees.")
>
> Figure 2: A tree $T$ and two graphs, $H$ and $F$, that are not trees.

> **NOTE:**
>
> *Remark 1* (A tree is a simple graph). A loop ([Definition: Loop](../chapters/graphs.llms.md#def-graph-loop)) $e$ at a vertex $v$ gives the circuit ([Definition: Circuit](../chapters/walks.llms.md#def-circuit)) $v, e, v$ of length 1, which is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)). Two parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)) $e_1$ and $e_2$ that join $u$ and $v$ give the circuit $u, e_1, v, e_2, u$ of length 2, which is a cycle, since $u \ne v$. So a graph with no cycles, and a tree ([Definition 1](#def-tree)) in particular, is simple ([Definition: Simple graph](../chapters/graphs.llms.md#def-simple-graph)). Each edge of a tree is the only edge with its two endpoints, so, as in [Example: Simple or not](../chapters/graphs.llms.md#exm-simple-graph), we write it as the set of its endpoints, and we write a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) in a tree by its vertices alone, as in [Solution 1](#sol-pipes).

> **NOTE:**
>
> **Theorem 1 (A tree has exactly one path between two vertices)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) with no loops ([Definition: Loop](../chapters/graphs.llms.md#def-graph-loop)). Then $G$ is a tree ([Definition 1](#def-tree)) if and only if, for every two vertices $u$ and $v$ of $G$, there is exactly one path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) from $u$ to $v$.

> **NOTE:**
>
> *Proof*. **A tree has exactly one path between two vertices.** Let $G$ be a tree, and let $u$ and $v$ be vertices of $G$. Since $G$ is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)), there is a walk from $u$ to $v$, so there is a path from $u$ to $v$, by [Theorem: A shortest walk is a path](../chapters/walks.llms.md#thm-walk-path).
>
> Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that there are two different paths from $u$ to $v$, written by their vertices ([Remark 1](#rem-tree-simple)) as
>
> $$\begin{aligned}
> u &= p_0, p_1, \ldots, p_m = v,
> \\ u &= q_0, q_1, \ldots, q_k = v.
> \end{aligned}$$
>
> If $p_j = q_j$ for every $j \le \min(m, k)$, the paths are the same: if $m < k$, then $q_m = p_m = v = q_k$ would repeat a vertex of the second path, and $k < m$ is ruled out in the same way. So there is a smallest $j \ge 1$ with $p_j \ne q_j$. Let $i = j - 1$, so that $p_i = q_i$ and $p_{i + 1} \ne q_{i + 1}$.
>
> The vertex $p_m = v = q_k$ of the first path is one of $q_{i + 1}, \ldots, q_k$. Let $a > i$ be the smallest index for which $p_a$ is one of $q_{i + 1}, \ldots, q_k$, say $p_a = q_b$ with $b > i$. Then
>
> $$p_i, p_{i + 1}, \ldots, p_a = q_b, q_{b - 1}, \ldots, q_{i + 1}, q_i = p_i$$
>
> is a closed walk from $p_i$ to itself. Its vertices before the last one are all different: $p_i, \ldots, p_a$ are vertices of a path, and so are $q_{b - 1}, \ldots, q_{i + 1}, q_i$; by the choice of $a$, none of $p_{i + 1}, \ldots, p_{a - 1}$ is one of $q_{i + 1}, \ldots, q_{b - 1}$; $p_a = q_b$ is not one of $q_{i + 1}, \ldots, q_{b - 1}$; and $p_i = q_i$ is not one of $q_{i + 1}, \ldots, q_{b - 1}$. Its length is $(a - i) + (b - i) \ge 3$, since both terms are at least 1, and $a = b = i + 1$ would give $p_{i + 1} = q_{i + 1}$. Each edge of the closed walk joins two consecutive vertices, and since there are at least three vertices before the last one, all different, no two of these pairs of consecutive vertices are the same set. So the edges are all different, and the closed walk is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)), which contradicts that $G$ is a tree. So there is exactly one path from $u$ to $v$.
>
> **A graph with exactly one path between every two vertices is a tree.** Suppose that $G$ has no loops and exactly one path between every two vertices. A path is a walk, so $G$ is connected. Suppose, for contradiction, that $G$ has a cycle $v_0, e_1, v_1, \ldots, e_n, v_n$, with $v_n = v_0$. Then $n \ge 2$, since a cycle of length 1 is a loop. Both
>
> $$\begin{aligned}
> & v_0, e_1, v_1,
> \\ & v_0, e_n, v_{n - 1}, e_{n - 1}, \ldots, e_2, v_1
> \end{aligned}$$
>
> are paths from $v_0$ to $v_1$, since the vertices $v_0, \ldots, v_{n - 1}$ of the cycle are all different. They are different paths: if $n \ge 3$, the first has length 1 and the second has length $n - 1 \ge 2$, and if $n = 2$, they use the edges $e_1$ and $e_2$, which are different since a cycle is a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)). This contradicts that there is exactly one path from $v_0$ to $v_1$. So $G$ has no cycles, and $G$ is a tree.

> **NOTE:**
>
> *Remark 2* (Why [Theorem 1](#thm-tree-paths) needs no loops). The graph with one vertex and one loop ([Definition: Loop](../chapters/graphs.llms.md#def-graph-loop)) shows that the condition of no loops in [Theorem 1](#thm-tree-paths) is needed: its only path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) from its vertex to itself is the path of length 0, but the loop is a cycle ([Remark 1](#rem-tree-simple)), so the graph is not a tree ([Definition 1](#def-tree)).

> **NOTE:**
>
> **Definition 2 (Forest)** A **[forest](https://en.wiktionary.org/wiki/forest)** ([Wikipedia contributors 2026](#ref-wikipedia_tree_graph_theory)) is a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) with no cycles ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)).

> **NOTE:**
>
> **Example 3 (A forest of four trees)** The graph $F$ of [Figure 2](#fig-trees-or-not) is a forest ([Definition 2](#def-forest)): taking out $d$, $f$, $g$ and $h$, which have degree 1, leaves no edges, so $F$ has no cycles, by [Lemma 1](#lem-degree-one). Its connected components ([Definition: Connected component](../chapters/walks.llms.md#def-connected-component)) are
>
> - the vertex $a$, with no edges;
> - the vertex $b$, with no edges;
> - the vertices $c$ and $d$, with the edge ${\mathopen{}\left\{c, d\right\}\mathclose{}}$;
> - the vertices $e$, $f$, $g$ and $h$, with the edges ${\mathopen{}\left\{e, f\right\}\mathclose{}}$, ${\mathopen{}\left\{e, g\right\}\mathclose{}}$ and ${\mathopen{}\left\{e, h\right\}\mathclose{}}$.
>
> Each of them is a tree ([Definition 1](#def-tree)). The tree $T$ of [Figure 2](#fig-trees-or-not) is a forest too, and the graph $H$ is not a forest.

> **NOTE:**
>
> *Remark 3* (Trees and forests). By their definitions, a tree ([Definition 1](#def-tree)) is a forest ([Definition 2](#def-forest)) that is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)). Each connected component ([Definition: Connected component](../chapters/walks.llms.md#def-connected-component)) of a forest is connected, and has no cycles, since a cycle in a subgraph is a cycle in the whole graph. So each connected component of a forest is a tree, which is where the name comes from. Some authors also require a forest to be not connected, so that a tree is not a forest; here a tree is a forest with one connected component.

# Definitions on this page

- [Definition 1 (Tree)](#def-tree)
- [Definition 2 (Forest)](#def-forest)

# References

Wikipedia contributors. 2026. *Tree (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Tree_(graph_theory)>.

Back to top
