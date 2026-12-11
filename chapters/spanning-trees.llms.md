# Spanning Trees

Code

Spanning trees, and the spanning trees that breadth-first and depth-first search build

Published

Last modified: 2026-12-10 19:04:32 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on trees:
>
> - spanning trees, and the theorem that a graph is connected if and only if it has a spanning tree;
> - the spanning trees that depth-first and breadth-first search build.
>
> Back edges and spanning forests of directed graphs are left out. The proofs, the examples and the exercises are new.

# 1 Spanning trees

> **NOTE:**
>
> **Exercise 1 (The fewest roads)** Seven towns, $a$ to $g$, lie in a valley, with $g$ in the middle. [Figure 1](#fig-hub) draws the nine roads that could be built between them. The county wants to build as few of these roads as it can, so that people can drive between every two towns. How many roads must it build?
>
> [![Seven labeled points. Six of them, a, b, c, d, e and f, sit at the corners of a hexagon in that order, each joined to the next, and f joined back to a. The seventh, g, sits in the middle and is joined to a, c and e.](../images/trees-hub.png)](../images/trees-hub.png "Figure 1: The towns and the roads that could be built.")
>
> Figure 1: The towns and the roads that could be built.

> **NOTE:**
>
> *Solution 1*. Six. The six roads ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, ${\mathopen{}\left\{c, g\right\}\mathclose{}}$, ${\mathopen{}\left\{g, e\right\}\mathclose{}}$, ${\mathopen{}\left\{e, d\right\}\mathclose{}}$ and ${\mathopen{}\left\{e, f\right\}\mathclose{}}$ are enough: they join $a$, $b$, $c$, $g$ and $e$ in a row, and $d$ and $f$ to $e$. Five roads are not enough. Before any road is built, the seven towns form seven groups of towns that can reach each other. Each road that is built either joins two towns of the same group, or joins two groups into one, so after $k$ roads there are at least $7 - k$ groups. To have only one group, the county needs $7 - k \le 1$, that is, $k \ge 6$.

> **NOTE:**
>
> **Definition 1 (Spanning tree)** A **[spanning tree](https://en.wiktionary.org/wiki/spanning_tree)** of a graph $G$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) ([Wikipedia contributors 2026c](#ref-wikipedia_spanning_tree)) is a subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ that is a tree ([Definition: Tree](../chapters/trees.llms.md#def-tree)) and has every vertex of $G$.

> **NOTE:**
>
> **Example 1 (A spanning tree of the town graph)** Let $W$ be the graph of [Figure 1](#fig-hub), the *town graph*. The six roads of [Solution 1](#sol-fewest-roads), with all seven towns, form a spanning tree ([Definition 1](#def-spanning-tree)) $S$ of $W$, drawn thick in [Figure 2](#fig-hub-spanning). $S$ is connected, by [Solution 1](#sol-fewest-roads). It has no cycles, by [Lemma: A vertex of degree 1 is on no cycle](../chapters/trees.llms.md#lem-degree-one): in $S$, take out $a$, $d$ and $f$, which have degree 1, then $b$, then $c$, then $g$, and $e$ is left with no edges.
>
> [![Seven points, a to f at the corners of a hexagon and g in the middle, joined by the nine roads of the town graph. Six edges are drawn thick: a to b, b to c, c to g, g to e, e to d, and e to f. The other three edges, c to d, f to a, and g to a, are drawn dashed.](../images/trees-hub-spanning.png)](../images/trees-hub-spanning.png "Figure 2: A spanning tree S of the town graph, in thick lines.")
>
> Figure 2: A spanning tree $S$ of the town graph, in thick lines.

> **NOTE:**
>
> **Theorem 1 (A graph is connected exactly when it has a spanning tree)** A graph $G$ ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) if and only if it has a spanning tree ([Definition 1](#def-spanning-tree)).

> **NOTE:**
>
> *Proof*. **A graph with a spanning tree is connected.** Let $S$ be a spanning tree of $G$, and let $u$ and $v$ be vertices of $G$. They are vertices of $S$, which is connected, so there is a walk from $u$ to $v$ in $S$, and it is also a walk in $G$.
>
> **A connected graph has a spanning tree.** We use strong induction ([Definition 2 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction)) on the number $m \ge 0$ of edges, proving that every connected graph with $m$ edges has a spanning tree. Let $G$ be a connected graph with $m$ edges, and suppose that every connected graph with fewer than $m$ edges has a spanning tree.
>
> If $G$ has no cycles ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)), it is a tree, and it is a spanning tree of itself.
>
> Otherwise, let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a cycle of $G$, with $v_n = v_0$, and let $H$ be the subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ with all the vertices of $G$ and all its edges but $e_1$. $H$ is connected. Take a walk in $G$ between two vertices, and change each step along $e_1$:
>
> - if $n = 1$, then $e_1$ is a loop at $v_0$, and the step $v_0, e_1, v_0$ can be left out;
> - if $n \ge 2$, then $e_1$ joins $v_0$ and $v_1$, and the walk $v_1, e_2, v_2, \ldots, e_n, v_0$ goes from $v_1$ to $v_0$ without $e_1$, since the edges of a cycle are all different; a step along $e_1$ from $v_1$ to $v_0$ can be replaced by it, and a step from $v_0$ to $v_1$ by it read backward.
>
> The result is a walk in $H$ between the same two vertices. $H$ has $m - 1$ edges, so by the induction hypothesis it has a spanning tree. That tree is a subgraph of $G$ with every vertex of $G$, so it is a spanning tree of $G$.
>
> By strong induction, every connected graph has a spanning tree.

> **NOTE:**
>
> **Corollary 1 (A connected graph has at least** $n - 1$ edges) Let $G = (V, E)$ be a connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) graph with $n$ vertices. Then ${\mathopen{}\left|E\right|\mathclose{}} \ge n - 1$, and ${\mathopen{}\left|E\right|\mathclose{}} = n - 1$ only if $G$ is a tree ([Definition: Tree](../chapters/trees.llms.md#def-tree)).

> **NOTE:**
>
> *Proof*. By [Theorem 1](#thm-spanning-tree), $G$ has a spanning tree $S = (V, E_S)$, which has $n - 1$ edges by [Theorem: A tree with](../chapters/rooted-trees.llms.md#thm-tree-edges) $n$ vertices has $n - 1$ edges. Since $E_S \subseteq E$, ${\mathopen{}\left|E\right|\mathclose{}} \ge {\mathopen{}\left|E_S\right|\mathclose{}} = n - 1$. If ${\mathopen{}\left|E\right|\mathclose{}} = n - 1$, then $E_S$ is a subset of $E$ with as many elements as $E$, so $E_S = E$, and $G = S$ is a tree.

> **NOTE:**
>
> **Example 2 (Counting edges instead of looking for cycles)**  
>
> - The town graph ([Example 1](#exm-spanning-tree)) has 7 vertices, so a connected subgraph with all seven towns has at least 6 edges, by [Corollary 1](#cor-connected-edges), as [Solution 1](#sol-fewest-roads) found.
> - The pipes graph $P$ of [Example: The pipes form a tree](../chapters/trees.llms.md#exm-pipes-tree) is connected and has 7 vertices and 6 edges. By [Corollary 1](#cor-connected-edges) it is a tree, without taking out any vertices.

> **NOTE:**
>
> **Definition 2 (Breadth-first search tree)** Let $G$ be a connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) graph with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), given by an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)), and let $s$ be a vertex of $G$. By [Theorem: Breadth-first search finds distances](../chapters/graph-search.llms.md#thm-bfs-distance), `bfs(G, s)` ([Definition: Breadth-first search](../chapters/graph-search.llms.md#def-bfs)) marks every vertex, and it marks each vertex $u \ne s$ in the pass through its loop that removes some vertex $v$ from its queue. The **[breadth-first search](https://en.wiktionary.org/wiki/breadth-first_search) [tree](https://en.wiktionary.org/wiki/tree)** of $G$ from $s$ ([Wikipedia contributors 2026a](#ref-wikipedia_breadth_first_search)) is the subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ with every vertex of $G$ and, for each vertex $u \ne s$, the edge ${\mathopen{}\left\{v, u\right\}\mathclose{}}$.

> **NOTE:**
>
> **Theorem 2 (Breadth-first search builds a spanning tree)** Let $G$ and $s$ be as in [Definition 2](#def-bfs-tree). Then the breadth-first search tree of $G$ from $s$ is a spanning tree ([Definition 1](#def-spanning-tree)) of $G$, and, with $s$ as its root, the level ([Definition: Level](../chapters/rooted-trees.llms.md#def-tree-level)) of each vertex $u$ is its distance $\operatorname{dist}(s, u)$ ([Definition: Distance](../chapters/graph-search.llms.md#def-graph-distance)) from $s$ in $G$.

> **NOTE:**
>
> *Proof*. Let $S$ be the breadth-first search tree, let $n$ be the number of vertices of $G$, and for each vertex $u \ne s$ let $v(u)$ be the vertex whose removal marks $u$, so that ${\mathopen{}\left\{v(u), u\right\}\mathclose{}}$ is the edge of $S$ for $u$. Since $v(u)$ was marked before $u$, $v(u) \ne u$.
>
> $S$ has $n - 1$ edges. There is one edge for each of the $n - 1$ vertices $u \ne s$. Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that two vertices $u \ne w$ give the same edge. Then $w = v(u)$ and $u = v(w)$, so $w$ was marked before $u$ and $u$ was marked before $w$, which is impossible. So these $n - 1$ edges are all different.
>
> $S$ is connected, and each level is the distance. We show, by strong induction ([Definition 2 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction)) on the order in which the vertices are marked, that for each vertex $u$ there is a path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) in $S$ from $s$ to $u$ of length $\texttt{dist}[u]$, whose vertices were marked in the order of the path. For $s$, the path $s$ has length $0 = \texttt{dist}[s]$. For $u \ne s$, the vertex $v(u)$ was marked earlier, so there is such a path from $s$ to $v(u)$ of length $\texttt{dist}[v(u)]$. All its vertices were marked no later than $v(u)$, so before $u$, and following it with the edge ${\mathopen{}\left\{v(u), u\right\}\mathclose{}}$ gives a path from $s$ to $u$, of length $\texttt{dist}[v(u)] + 1 = \texttt{dist}[u]$ ([Definition: Breadth-first search](../chapters/graph-search.llms.md#def-bfs)).
>
> So $S$ has a walk from $s$ to every vertex, and two of these walks, one read backward, join any two vertices. $S$ is connected with $n$ vertices and $n - 1$ edges, so it is a tree by [Corollary 1](#cor-connected-edges). With root $s$, the path just built is the only path from $s$ to $u$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)), so $\operatorname{level}(u) = \texttt{dist}[u] = \operatorname{dist}(s, u)$, by [Theorem: Breadth-first search finds distances](../chapters/graph-search.llms.md#thm-bfs-distance).

> **NOTE:**
>
> **Example 3 (A breadth-first search tree of the town graph)** Give the town graph ([Example 1](#exm-spanning-tree)) the adjacency list in which each list is in alphabetical order:
>
> $$\begin{aligned}
> a &: b, f, g
> & b &: a, c
> & c &: b, d, g
> & d &: c, e
> \\ e &: d, f, g
> & f &: a, e
> & g &: a, c, e
> \end{aligned}$$
>
> Then `bfs` ([Definition: Breadth-first search](../chapters/graph-search.llms.md#def-bfs)) from $a$ runs as follows:
>
> | Removed $v$ | Newly marked $u$, with `dist[u]` | $Q$ after the pass |
> |:-----------:|:--------------------------------:|:------------------:|
> |     $a$     |    $b$ (1), $f$ (1), $g$ (1)     |     $b, f, g$      |
> |     $b$     |             $c$ (2)              |     $f, g, c$      |
> |     $f$     |             $e$ (2)              |     $g, c, e$      |
> |     $g$     |               none               |       $c, e$       |
> |     $c$     |             $d$ (3)              |       $e, d$       |
> |     $e$     |               none               |        $d$         |
> |     $d$     |               none               |       empty        |
>
> The breadth-first search tree ([Definition 2](#def-bfs-tree)) from $a$ has the six edges
>
> $${\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{a, f\right\}\mathclose{}}, {\mathopen{}\left\{a, g\right\}\mathclose{}}, {\mathopen{}\left\{b, c\right\}\mathclose{}}, {\mathopen{}\left\{f, e\right\}\mathclose{}}, {\mathopen{}\left\{c, d\right\}\mathclose{}},$$
>
> drawn thick in [Figure 3](#fig-hub-bfs). With root $a$, its levels are the distances from $a$, as [Theorem 2](#thm-bfs-tree) says: $b$, $f$ and $g$ are at level 1, $c$ and $e$ at level 2, and $d$ at level 3. It is a different spanning tree from the one of [Example 1](#exm-spanning-tree).
>
> [![Seven points, a to f at the corners of a hexagon and g in the middle, joined by the nine roads of the town graph. Six edges are drawn thick: a to b, a to f, a to g, b to c, c to d, and f to e. The other three edges, d to e, g to c, and g to e, are drawn dashed.](../images/trees-hub-bfs.png)](../images/trees-hub-bfs.png "Figure 3: The breadth-first search tree of the town graph from a, in thick lines.")
>
> Figure 3: The breadth-first search tree of the town graph from $a$, in thick lines.

> **NOTE:**
>
> **Lemma 1 (Depth-first search calls itself once on each vertex)** Let $G$ be a connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) graph with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), given by an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)), and let $s$ be a vertex of $G$. Then `dfs(G, s)` ([Definition: Depth-first search](../chapters/graph-search.llms.md#def-dfs)) makes exactly one call `dfs(G, u)` on each vertex $u$ of $G$, and for $u \ne s$ that call is made by a call `dfs(G, v)` with $v$ adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) to $u$.

> **NOTE:**
>
> *Proof*. **At most one call.** Apart from the first call, a call `dfs(G, u)` is made only when $u$ is not marked, and every call `dfs(G, u)` marks $u$ before it makes any other call. Marks are never removed, so after the first call on $u$, $u$ stays marked, and no later call on $u$ is made.
>
> **At least one call.** Since $G$ is connected, there is a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $s$ to every vertex, so [Theorem: Depth-first search finds what can be reached](../chapters/graph-search.llms.md#thm-dfs-reachable) says that `dfs(G, s)` marks every vertex. A vertex is marked only by a call on it, so there is a call on every vertex.
>
> **Who makes the call.** For $u \ne s$, the call on $u$ is not the first call, so it is made by a call `dfs(G, v)` while it goes through the list of $v$, and $u$ is in that list, so $u$ is adjacent to $v$.

> **NOTE:**
>
> **Definition 3 (Depth-first search tree)** Let $G$ be a connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) graph with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), given by an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)), and let $s$ be a vertex of $G$. By [Lemma 1](#lem-dfs-one-call), `dfs(G, s)` ([Definition: Depth-first search](../chapters/graph-search.llms.md#def-dfs)) makes exactly one call `dfs(G, u)` on each vertex $u$, and for $u \ne s$ that call is made by a call `dfs(G, v)` for some vertex $v$. The **[depth-first search](https://en.wiktionary.org/wiki/depth-first_search) [tree](https://en.wiktionary.org/wiki/tree)** of $G$ from $s$ ([Wikipedia contributors 2026b](#ref-wikipedia_depth_first_search)) is the subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $G$ with every vertex of $G$ and, for each vertex $u \ne s$, the edge ${\mathopen{}\left\{v, u\right\}\mathclose{}}$.

> **NOTE:**
>
> **Theorem 3 (Depth-first search builds a spanning tree)** Let $G$ and $s$ be as in [Definition 3](#def-dfs-tree). Then the depth-first search tree of $G$ from $s$ is a spanning tree ([Definition 1](#def-spanning-tree)) of $G$.

> **NOTE:**
>
> *Proof*. Let $S$ be the depth-first search tree, let $n$ be the number of vertices of $G$, and for each vertex $u \ne s$ let $v(u)$ be the vertex whose call makes the call `dfs(G, u)`. The call on $v(u)$ starts before the call on $u$, so $v(u) \ne u$.
>
> $S$ has $n - 1$ edges. There is one edge ${\mathopen{}\left\{v(u), u\right\}\mathclose{}}$ for each of the $n - 1$ vertices $u \ne s$. If two vertices $u \ne w$ gave the same edge, then $w = v(u)$ and $u = v(w)$, so the call on $w$ started before the call on $u$, and the call on $u$ started before the call on $w$, which is impossible.
>
> $S$ is connected. By strong induction ([Definition 2 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction)) on the order in which the calls start, there is a walk in $S$ from $s$ to each vertex $u$: for $u = s$ the walk $s$, and for $u \ne s$ a walk from $s$ to $v(u)$, whose call started earlier, followed by the edge ${\mathopen{}\left\{v(u), u\right\}\mathclose{}}$. Two of these walks, one read backward, join any two vertices.
>
> $S$ is connected with $n$ vertices and $n - 1$ edges, so it is a tree by [Corollary 1](#cor-connected-edges), and it has every vertex of $G$.

> **NOTE:**
>
> **Example 4 (A depth-first search tree of the town graph)** With the adjacency list of [Example 3](#exm-bfs-tree), `dfs` ([Definition: Depth-first search](../chapters/graph-search.llms.md#def-dfs)) from $a$ makes these calls, each indented under the call that made it:
>
> ``` text
> dfs(W, a)             marks a; its list is b, f, g
>   dfs(W, b)           marks b; its list is a, c
>     dfs(W, c)         marks c; its list is b, d, g
>       dfs(W, d)       marks d; its list is c, e
>         dfs(W, e)     marks e; its list is d, f, g
>           dfs(W, f)   marks f; a and e are marked, so it returns
>           dfs(W, g)   marks g; a, c and e are marked, so it returns
> ```
>
> After that every vertex is marked, and each call returns in turn. The depth-first search tree ([Definition 3](#def-dfs-tree)) from $a$ has the six edges
>
> $${\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{b, c\right\}\mathclose{}}, {\mathopen{}\left\{c, d\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{e, f\right\}\mathclose{}}, {\mathopen{}\left\{e, g\right\}\mathclose{}},$$
>
> drawn thick in [Figure 4](#fig-hub-dfs). With root $a$, it has height 5, with $f$ and $g$ at level 5, while the breadth-first search tree of [Example 3](#exm-bfs-tree) has height 3. The level of $g$ is 5, but $\operatorname{dist}(a, g) = 1$: unlike the breadth-first search tree, the depth-first search tree does not give distances.
>
> [![Seven points, a to f at the corners of a hexagon and g in the middle, joined by the nine roads of the town graph. Six edges are drawn thick: a to b, b to c, c to d, d to e, e to f, and e to g. The other three edges, f to a, g to a, and g to c, are drawn dashed.](../images/trees-hub-dfs.png)](../images/trees-hub-dfs.png "Figure 4: The depth-first search tree of the town graph from a, in thick lines.")
>
> Figure 4: The depth-first search tree of the town graph from $a$, in thick lines.

> **NOTE:**
>
> *Remark 1* (Further reading).
>
> - Margaret Fleck’s [*Building Blocks for Theoretical Computer Science*](https://mfleck.cs.illinois.edu/building-blocks/index-sp2020.html) covers trees in Chapter 13, after recursive definitions in Chapter 12.
> - Alan Doerr and Kenneth Levasseur’s [*Applied Discrete Structures*](https://discretemath.org/) covers trees in Chapter 10.
> - Section 2.3.4 of Harold Abelson and Gerald Jay Sussman’s [*Structure and Interpretation of Computer Programs*](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book.html) builds Huffman encoding trees in Scheme, a language close to Racket.

# Definitions on this page

- [Definition 1 (Spanning tree)](#def-spanning-tree)
- [Definition 2 (Breadth-first search tree)](#def-bfs-tree)
- [Definition 3 (Depth-first search tree)](#def-dfs-tree)

# References

Wikipedia contributors. 2026a. *Breadth-First Search — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Breadth-first_search>.

Wikipedia contributors. 2026b. *Depth-First Search — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Depth-first_search>.

Wikipedia contributors. 2026c. *Spanning Tree — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Spanning_tree>.

Back to top
