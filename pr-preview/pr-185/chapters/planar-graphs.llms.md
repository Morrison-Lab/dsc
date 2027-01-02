# Planar Graphs

Code

Drawings without crossings, Euler’s formula, and coloring planar graphs

Published

Last modified: 2027-01-02 00:19:24 (PST)

> **NOTE:**
>
> The definitions of a [planar graph](#def-planar-graph) and of the [faces](#def-face) of a drawing, Euler’s formula and its proof, the two bounds on the number of edges and their proofs, the proofs that $K_5$ and $K_{3,3}$ are not planar, the statement of Kuratowski’s theorem, and the proof that six colors are enough follow Chapter 17 of Koltun [\[1\]](#ref-koltun2008cs103x). The examples and the exercises are new.

# 1 Drawing graphs without crossings

> **NOTE:**
>
> **Exercise 1 (Drawing** $K_4$ without crossings) Draw the [complete graph](../chapters/special-graphs.llms.md#def-complete-graph) $K_4$ in the plane, with each vertex a point and each edge a curve between its endpoints, so that no two edges cross.

> **NOTE:**
>
> *Solution 1*. Put the [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) $a$, $b$, and $c$ of $K_4$ at the corners of a triangle and $d$ inside it ([Figure 1](#fig-k4-plane)). The sides of the triangle are three [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), and straight segments from $d$ to the corners are the other three. These segments stay inside the triangle and meet only at $d$, so no two of the six edges cross.
>
> [![Four vertices labeled a, b, c, and d. Vertices a, b, and c are the corners of a triangle whose sides are three edges, and d sits inside the triangle, with a straight edge to each corner. No two of the six edges cross.](../images/graphs-k4-plane.svg)](../images/graphs-k4-plane.svg "Figure 1: A drawing of K_4 in which no two edges cross.")
>
> Figure 1: A drawing of $K_4$ in which no two [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) cross.

> **NOTE:**
>
> **Definition 1 (Planar graph)**  
>
> A *drawing* of a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) puts each vertex at a different point of the plane and draws each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) as a curve between the points of its endpoints [\[1, Sec. 17.1\]](#ref-koltun2008cs103x). A **planar graph** is a graph that has a drawing with these three properties [\[2\]](#ref-wiktionary_planar_graph):
>
> - no curve crosses or touches itself, except that the curve of a [loop](../chapters/graphs.llms.md#def-graph-loop) starts and ends at the same point;
> - no curve passes through a vertex other than its endpoints;
> - any two curves meet only at an endpoint they share.
>
> Such a drawing is called a *plane drawing*.

> **NOTE:**
>
> **Definition 2 (Face)** Fix a [plane drawing](#def-planar-graph) of a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges). Call two points of the plane that are not on the drawing *equivalent* if some curve joins them without meeting the drawing. This is an [equivalence relation](../chapters/equivalence-relations.llms.md#def-equivalence-relation), and its [equivalence classes](../chapters/equivalence-relations.llms.md#def-equivalence-class) are the **[faces](https://en.wiktionary.org/wiki/face)** of the drawing [\[1, Sec. 17.1\]](#ref-koltun2008cs103x). The face that contains every point far enough from the drawing is the *outer face*.

> **NOTE:**
>
> **Example 1 (The faces of a drawing of** $K_4$) The drawing of $K_4$ in [Figure 1](#fig-k4-plane) has four [faces](#def-face): the three triangles $abd$, $bcd$ and $acd$ inside the outer triangle, and the outer face, outside the triangle $abc$. A point inside one of the small triangles cannot reach any other face without crossing one of the segments.

> **NOTE:**
>
> **Theorem 1 (The Jordan curve theorem: a drawn cycle has two faces)** A [plane drawing](#def-planar-graph) of a [cycle](../chapters/walks.llms.md#def-graph-cycle) has exactly two [faces](#def-face), one bounded and one unbounded, and the drawing is the boundary of both [\[1, Theorem 17.1.1\]](#ref-koltun2008cs103x). Let $f$ denote the number of faces. Then
>
> $$f = 2.
> \tag{1}$$

> **NOTE:**
>
> *Remark 1* (Why the Jordan curve theorem is stated without proof). The theorem looks obvious, but a curve can wind and wiggle a great deal, and a proof that covers every curve is hard [\[1, Sec. 17.1\]](#ref-koltun2008cs103x). These notes use the theorem without proving it.

> **NOTE:**
>
> **Corollary 1 (An edge on a cycle is on the boundary of two faces)** In a [plane drawing](#def-planar-graph) of a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) $e$ that lies on a [cycle](../chapters/walks.llms.md#def-graph-cycle) is on the boundary of exactly two different [faces](#def-face) [\[1, Corollary 17.1.2\]](#ref-koltun2008cs103x):
>
> $${\mathopen{}\left|{{\mathopen{}\left\{t : \text{face } t \text{ has } e \text{ on its boundary}\right\}\mathclose{}}}\right|\mathclose{}} = 2.
> \tag{2}$$
>
> This corollary follows from [Theorem 1](#thm-jordan-curve). These notes use both results without proof.

# 2 Euler’s formula

> **NOTE:**
>
> **Theorem 2 (Euler’s formula: in a plane drawing of a connected graph, vertices minus edges plus faces is 2)**  
>
> Let $G$ be a [connected graph](../chapters/walks.llms.md#def-connected) with $n$ vertices and $m$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), and take a [plane drawing](#def-planar-graph) of $G$ with $f$ [faces](#def-face). Then the number of vertices, minus the number of edges, plus the number of faces, is 2 [\[1, Theorem 17.2.1\]](#ref-koltun2008cs103x):
>
> $$n - m + f = 2.
> \tag{3}$$

> **NOTE:**
>
> *Proof*. The proof is by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on the number $m$ of edges.
>
> If $m = 0$, then $G$ has one vertex, since a walk between two different vertices would need an edge. The drawing is one point, which leaves the whole rest of the plane as one face. So $n - m + f = 1 - 0 + 1 = 2$.
>
> Suppose $k \ge 0$, and that [Equation 3](#eq-euler-formula) holds for every connected graph with $k$ edges and every plane drawing of it. Let $G$ be a connected graph with $n$ vertices and $k + 1$ edges, drawn in the plane with $f$ faces. There are two cases.

> **NOTE:**
>
> *Proof* (continued). *Case 1:* $G$ is a [tree](../chapters/trees.llms.md#def-tree). By [Theorem: A tree with](../chapters/rooted-trees.llms.md#thm-tree-edges) $n$ vertices has $n - 1$ edges, $G$ has $n - 1$ edges, so $n = k + 2$. A tree has no cycle to enclose a region, so its drawing has one [face](#def-face) [\[1, proof of Theorem 17.2.1\]](#ref-koltun2008cs103x). Then
>
> $$n - \mathopen{}\left(k + 1\right)\mathclose{} + f = \mathopen{}\left(k + 2\right)\mathclose{} - \mathopen{}\left(k + 1\right)\mathclose{} + 1 = 2.
> \tag{4}$$

> **NOTE:**
>
> *Proof* (continued). *Case 2:* $G$ is not a tree. $G$ is connected, so by the definition of a [tree](../chapters/trees.llms.md#def-tree) it has a [cycle](../chapters/walks.llms.md#def-graph-cycle) $C$. Let $e$ be an edge of $C$, with endpoints $u$ and $v$, and let $G'$ be $G$ with $e$ removed, drawn as in $G$ without the curve of $e$.
>
> $G'$ is connected. A walk in $G$ that uses $e$ can go around the rest of $C$ from $u$ to $v$ instead, so every two vertices of $G'$ are still joined by a walk.

> **NOTE:**
>
> *Proof* (continued). By [Corollary 1](#cor-cycle-edge-faces), $e$ is on the boundary of two different faces of $G$. Removing the curve of $e$ joins those two faces into one and leaves the other faces as they were, so the drawing of $G'$ has $f - 1$ faces.
>
> $G'$ is connected, with $n$ vertices and $k$ edges, so the induction hypothesis gives
>
> $$\begin{aligned}
> 2 &= n - k + \mathopen{}\left(f - 1\right)\mathclose{}
> \\&= n - \mathopen{}\left(k + 1\right)\mathclose{} + f.
> \end{aligned}
> \tag{5}$$
>
> In both cases [Equation 3](#eq-euler-formula) holds for $G$.

> **NOTE:**
>
> **Example 2 (Checking Euler’s formula on** $K_4$ and on a tree)  
>
> - The drawing of $K_4$ in [Figure 1](#fig-k4-plane) has $n = 4$ vertices, $m = 6$ edges and $f = 4$ faces ([Example 1](#exm-k4-faces)), and $4 - 6 + 4 = 2$.
> - A [tree](../chapters/trees.llms.md#def-tree) with $n$ vertices has $m = n - 1$ edges ([Theorem: A tree with](../chapters/rooted-trees.llms.md#thm-tree-edges) $n$ vertices has $n - 1$ edges), and each of its [plane drawings](#def-planar-graph) has $f = 1$ face, so $n - \mathopen{}\left(n - 1\right)\mathclose{} + 1 = 2$.
>
> Two plane drawings of the same connected graph can have different faces, but by [Euler’s formula](#thm-euler-formula) they always have the same number of faces, $f = 2 - n + m$.

> **NOTE:**
>
> TrevTutor proves [Euler’s formula](#thm-euler-formula) by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on the number of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) and then uses it to bound the number of edges and show that $K_5$ and $K_{3,3}$ are not [planar](#def-planar-graph) in [Euler’s Theorem](https://www.youtube.com/watch?v=miAyelTI5sQ) (19 min) [\[3\]](#ref-trevtutorgraphs). The video bounds the edges of a [planar graph](#def-planar-graph) with no [loops](../chapters/graphs.llms.md#def-graph-loop) and more than two edges, but the bound also needs a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with no [parallel edges](../chapters/graphs.llms.md#def-parallel-edges), as in the [edge bound](#thm-planar-edge-bound) later on this page.

> **NOTE:**
>
> **Exercise 2 (Counting the panels of a soccer ball)** The seams of a classic soccer ball form a [connected graph](../chapters/walks.llms.md#def-connected) with 60 [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges), where the seams meet, and 90 [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). Cutting a hole in one panel and stretching the ball flat gives a [plane drawing](#def-planar-graph) of this [graph](../chapters/graphs.llms.md#def-graph-vertices-edges). Each panel becomes one [face](#def-face) of the drawing, and the panel with the hole becomes the outer face.
>
> How many panels does the ball have?

> **NOTE:**
>
> *Solution 2*. [Euler’s formula](#thm-euler-formula) with $n = 60$ and $m = 90$ gives $60 - 90 + f = 2$, so the drawing has $f = 32$ [faces](#def-face), and the ball has 32 panels, one for each face.

# 3 Graphs that are not planar

> **NOTE:**
>
> **Theorem 3 (A simple planar graph with** $n \ge 3$ vertices has at most $3n - 6$ edges) Let $G$ be a [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) with $m$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) and $n$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges), where $n$ is at least 3. Then the number of edges is at most 6 less than three times the number of vertices [\[1, Theorem 17.2.2(a)\]](#ref-koltun2008cs103x):
>
> $$m \le 3n - 6.
> \tag{6}$$

> **NOTE:**
>
> *Proof*. Suppose first that $G$ is [connected](../chapters/walks.llms.md#def-connected).
>
> If $G$ is a [tree](../chapters/trees.llms.md#def-tree), then $m = n - 1$ by [Theorem: A tree with](../chapters/rooted-trees.llms.md#thm-tree-edges) $n$ vertices has $n - 1$ edges, and $3n - 6 - \mathopen{}\left(n - 1\right)\mathclose{} = 2n - 5 \ge 1$ since $n \ge 3$, so $m \le 3n - 6$.
>
> Otherwise $G$ has a [cycle](../chapters/walks.llms.md#def-graph-cycle). Take a [plane drawing](#def-planar-graph) of $G$ with $f$ [faces](#def-face), and for each face $t$ let $\alpha(t)$ be the number of edges on its boundary. Each edge is on the boundary of at most two faces, so
>
> $$\sum_t \alpha(t) \le 2m.
> \tag{7}$$

> **NOTE:**
>
> *Proof* (continued). The boundary of each [face](#def-face) contains a [cycle](../chapters/walks.llms.md#def-graph-cycle) of $G$ [\[1, proof of Proposition 17.2.3\]](#ref-koltun2008cs103x). $G$ is simple, so it has no [loops](../chapters/graphs.llms.md#def-graph-loop) and no [parallel edges](../chapters/graphs.llms.md#def-parallel-edges), and each of its cycles has at least three edges. So $\alpha(t) \ge 3$ for every face $t$, and
>
> $$3f \le \sum_t \alpha(t) \le 2m.
> \tag{8}$$

> **NOTE:**
>
> *Proof* (continued). By [Euler’s formula](#thm-euler-formula), $f = 2 - n + m$. Putting this into [Equation 8](#eq-face-edge-count) gives
>
> $$\begin{aligned}
> 3\mathopen{}\left(2 - n + m\right)\mathclose{} &\le 2m
> \\6 - 3n + 3m &\le 2m
> \\m &\le 3n - 6.
> \end{aligned}
> \tag{9}$$

> **NOTE:**
>
> *Proof* (continued). If $G$ is not connected, adding an edge between two of its [connected components](../chapters/walks.llms.md#def-connected-component) keeps it [simple](../chapters/graphs.llms.md#def-simple-graph) and can be drawn without crossings [\[1, proof of Theorem 17.2.2\]](#ref-koltun2008cs103x). Adding such edges until the graph is connected gives a connected simple planar graph with the same $n$ vertices and at least $m$ edges. That graph has at most $3n - 6$ edges, by the connected case, so $m \le 3n - 6$.

> **NOTE:**
>
> **Corollary 2 (**$K_5$ is not planar)  
>
> The [complete graph](../chapters/special-graphs.llms.md#def-complete-graph) $K_5$ is not [planar](#def-planar-graph) [\[1, Sec. 17.2\]](#ref-koltun2008cs103x). This result follows from [Theorem 3](#thm-planar-edge-bound).

> **NOTE:**
>
> *Proof*. $K_5$ is [simple](../chapters/graphs.llms.md#def-simple-graph) and has $n = 5$ vertices. Each of its ${\binom{5}{2}} = 10$ pairs of vertices is joined by one edge, so it has $m = 10$ edges. If it were planar, [Theorem 3](#thm-planar-edge-bound) would give $10 \le 3 \cdot 5 - 6 = 9$, which is false.

> **NOTE:**
>
> **Definition 3 (Complete bipartite graph)** For [positive integers](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $i$ and $j$, the **[complete bipartite graph](https://en.wiktionary.org/wiki/complete_bipartite_graph)** $K_{i,j}$ [\[1, Sec. 15.3\]](#ref-koltun2008cs103x) is the [simple graph](../chapters/graphs.llms.md#def-simple-graph) whose vertices are split into a set $V_1$ of $i$ vertices and a set $V_2$ of $j$ vertices, with an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) joining each vertex of $V_1$ to each vertex of $V_2$ and no other edges. It is [bipartite](../chapters/special-graphs.llms.md#def-bipartite), and it has $ij$ edges.

> **NOTE:**
>
> **Example 3 (Drawing** $K_{3,3}$) [Figure 2](#fig-k33) draws the [complete bipartite graph](#def-complete-bipartite) $K_{3,3}$, with $V_1 = {\mathopen{}\left\{a, b, c\right\}\mathclose{}}$ in the top row and $V_2 = {\mathopen{}\left\{x, y, z\right\}\mathclose{}}$ in the bottom row. Each of the three [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) in the top row has an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) to each of the three in the bottom row, so there are $3 \cdot 3 = 9$ edges.
>
> [![Six vertices in two rows: a, b, and c on top, and x, y, and z below. Nine lines join every top vertex to every bottom vertex. No line joins two vertices in the same row.](../images/graphs-k33.svg)](../images/graphs-k33.svg "Figure 2: The complete bipartite graph K_{3,3}.")
>
> Figure 2: The [complete bipartite graph](#def-complete-bipartite) $K_{3,3}$.

> **NOTE:**
>
> **Theorem 4 (A simple planar graph with** $n \ge 3$ vertices and no 3-cycle has at most $2n - 4$ edges) Let $G$ be a [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) with $m$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) and $n$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges), where $n$ is at least 3, and with no [cycle](../chapters/walks.llms.md#def-graph-cycle) of three edges. Then the number of edges is at most 4 less than twice the number of vertices [\[1, Proposition 17.2.3\]](#ref-koltun2008cs103x):
>
> $$m \le 2n - 4.
> \tag{10}$$

> **NOTE:**
>
> *Proof*. The proof follows the proof of [Theorem 3](#thm-planar-edge-bound), with 4 in place of 3. As there, adding edges between [connected components](../chapters/walks.llms.md#def-connected-component) reduces the claim to a [connected](../chapters/walks.llms.md#def-connected) $G$. Such an edge joins two vertices with no walk between them, so it lies on no cycle and makes no 3-cycle.
>
> If $G$ is a [tree](../chapters/trees.llms.md#def-tree), then $m = n - 1$ by [Theorem: A tree with](../chapters/rooted-trees.llms.md#thm-tree-edges) $n$ vertices has $n - 1$ edges, and $2n - 4 - \mathopen{}\left(n - 1\right)\mathclose{} = n - 3 \ge 0$, so $m \le 2n - 4$.

> **NOTE:**
>
> *Proof* (continued). Otherwise, take a [plane drawing](#def-planar-graph) of $G$ with $f$ [faces](#def-face), and let $\alpha(t)$ be the number of edges on the boundary of face $t$. The boundary of each face contains a cycle of $G$. $G$ is simple and has no cycle of three edges, so each of its cycles has at least four edges, and $\alpha(t) \ge 4$. Each edge is on the boundary of at most two faces, so
>
> $$4f \le \sum_t \alpha(t) \le 2m.
> \tag{11}$$

> **NOTE:**
>
> *Proof* (continued). By [Euler’s formula](#thm-euler-formula), $f = 2 - n + m$, so
>
> $$\begin{aligned}
> 4\mathopen{}\left(2 - n + m\right)\mathclose{} &\le 2m
> \\8 - 4n + 4m &\le 2m
> \\2m &\le 4n - 8
> \\m &\le 2n - 4.
> \end{aligned}
> \tag{12}$$

> **NOTE:**
>
> **Corollary 3 (**$K_{3,3}$ is not planar)  
>
> The [complete bipartite graph](#def-complete-bipartite) $K_{3,3}$ is not [planar](#def-planar-graph) [\[1, Theorem 17.2.4\]](#ref-koltun2008cs103x). This result follows from [Theorem 4](#thm-triangle-free-edge-bound).

> **NOTE:**
>
> *Proof*. $K_{3,3}$ has $n = 6$ vertices and $m = 3 \cdot 3 = 9$ edges, and $9 \le 3 \cdot 6 - 6 = 12$, so [Theorem 3](#thm-planar-edge-bound) does not settle the question.
>
> $K_{3,3}$ has no [cycle](../chapters/walks.llms.md#def-graph-cycle) of three edges. Any three of its vertices include two on the same side, and two vertices on the same side are not joined by an edge. If $K_{3,3}$ were planar, [Theorem 4](#thm-triangle-free-edge-bound) would give $9 \le 2 \cdot 6 - 4 = 8$, which is false.

> **NOTE:**
>
> **Exercise 3 (Three printers and four computers)** An office wants a separate cable from each of its 3 printers to each of its 4 computers.
>
> Explain why no drawing of this network in the plane keeps every two cables from crossing.

> **NOTE:**
>
> *Solution 3*. The printers, computers, and cables form the [complete bipartite graph](#def-complete-bipartite) $K_{3,4}$, which has $n = 3 + 4 = 7$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and $m = 3 \cdot 4 = 12$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). Every edge joins a printer to a computer, so a [cycle](../chapters/walks.llms.md#def-graph-cycle) alternates between the two kinds and has an even number of edges, never three.
>
> A drawing with no crossings would make $K_{3,4}$ [planar](#def-planar-graph). Then [Theorem 4](#thm-triangle-free-edge-bound) would give $12 \le 2 \cdot 7 - 4 = 10$, which is false.
>
> There is also a shorter argument. Without one of the computers, the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) is $K_{3,3}$, so a drawing of $K_{3,4}$ with no crossings would hold one of $K_{3,3}$, and [Corollary 3](#cor-k33-nonplanar) says that there is none.

> **NOTE:**
>
> **Exercise 4 (A network with too many links)** A network design has 8 routers and 19 cables. Each cable joins two different routers, and no two cables join the same two routers. Can the network be laid out on a circuit board with no two cables crossing?

> **NOTE:**
>
> *Solution 4*. No. The routers and cables form a [simple graph](../chapters/graphs.llms.md#def-simple-graph) with $n = 8$ vertices and $m = 19$ edges. A layout with no crossings would be a [plane drawing](#def-planar-graph), and then [Theorem 3](#thm-planar-edge-bound) would give $19 \le 3 \cdot 8 - 6 = 18$, which is false.

# 4 Kuratowski’s theorem

> **NOTE:**
>
> **Definition 4 (Edge subdivision)** Let $G = (V, E)$ be a [simple graph](../chapters/graphs.llms.md#def-simple-graph) with an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{u, v\right\}\mathclose{}}$, and let $x$ be a new [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges), not in $V$. The **edge subdivision** of ${\mathopen{}\left\{u, v\right\}\mathclose{}}$ is the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $H$ made from $G$ by putting the edges ${\mathopen{}\left\{u, x\right\}\mathclose{}}$ and ${\mathopen{}\left\{x, v\right\}\mathclose{}}$ in place of that edge [\[1, Definition 17.2.5\]](#ref-koltun2008cs103x):
>
> $$H = \mathopen{}\left(V \cup {\mathopen{}\left\{x\right\}\mathclose{}}, \; \mathopen{}\left(E \setminus {\mathopen{}\left\{{\mathopen{}\left\{u, v\right\}\mathclose{}}\right\}\mathclose{}}\right)\mathclose{} \cup {\mathopen{}\left\{{\mathopen{}\left\{u, x\right\}\mathclose{}}, {\mathopen{}\left\{x, v\right\}\mathclose{}}\right\}\mathclose{}}\right)\mathclose{}
> \tag{13}$$

> **NOTE:**
>
> **Example 4 (Subdividing an edge of a triangle)**  
>
> The [cycle graph](../chapters/special-graphs.llms.md#def-cycle-graph) $C_3$ with [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) $r$, $s$, and $t$ has the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{r, s\right\}\mathclose{}}$, ${\mathopen{}\left\{s, t\right\}\mathclose{}}$, and ${\mathopen{}\left\{t, r\right\}\mathclose{}}$. The [edge subdivision](#def-edge-subdivision) of ${\mathopen{}\left\{t, r\right\}\mathclose{}}$ with the new vertex $x$ removes that edge and adds ${\mathopen{}\left\{t, x\right\}\mathclose{}}$ and ${\mathopen{}\left\{x, r\right\}\mathclose{}}$. The result has the edges ${\mathopen{}\left\{r, s\right\}\mathclose{}}$, ${\mathopen{}\left\{s, t\right\}\mathclose{}}$, ${\mathopen{}\left\{t, x\right\}\mathclose{}}$, and ${\mathopen{}\left\{x, r\right\}\mathclose{}}$, which make a cycle graph $C_4$.

> **NOTE:**
>
> **Definition 5 (Subdivision of a graph)**  
>
> A **subdivision** of a [simple graph](../chapters/graphs.llms.md#def-simple-graph) $G$ is a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) that can be made from $G$ by zero or more [edge subdivisions](#def-edge-subdivision), one after another [\[1, Definition 17.2.5\]](#ref-koltun2008cs103x).

> **NOTE:**
>
> **Example 5 (A cycle graph as a subdivision of a triangle)**  
>
> Each [edge subdivision](#def-edge-subdivision) of a [cycle graph](../chapters/special-graphs.llms.md#def-cycle-graph) puts one more [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) on the [cycle](../chapters/walks.llms.md#def-graph-cycle), so it changes $C_n$ to $C_{n+1}$. Starting from $C_3$, three edge subdivisions make $C_4$, then $C_5$, then $C_6$. So $C_6$ is a [subdivision](#def-subdivision) of $C_3$. $C_3$ is also a subdivision of itself, made by zero edge subdivisions.

> **NOTE:**
>
> **Definition 6 (Petersen graph)** The **Petersen graph** is the [simple graph](../chapters/graphs.llms.md#def-simple-graph) with the ten [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) $a, b, c, d, e, f, g, h, i, j$ and these fifteen [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) [\[4\]](#ref-wiktionary_petersen_graph), [\[5\]](#ref-wikipedia_petersen_graph):
>
> $$\begin{aligned}
> &{\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{b, c\right\}\mathclose{}}, {\mathopen{}\left\{c, d\right\}\mathclose{}}, {\mathopen{}\left\{d, e\right\}\mathclose{}}, {\mathopen{}\left\{e, a\right\}\mathclose{}}
> \\&{\mathopen{}\left\{a, f\right\}\mathclose{}}, {\mathopen{}\left\{b, g\right\}\mathclose{}}, {\mathopen{}\left\{c, h\right\}\mathclose{}}, {\mathopen{}\left\{d, i\right\}\mathclose{}}, {\mathopen{}\left\{e, j\right\}\mathclose{}}
> \\&{\mathopen{}\left\{f, h\right\}\mathclose{}}, {\mathopen{}\left\{h, j\right\}\mathclose{}}, {\mathopen{}\left\{j, g\right\}\mathclose{}}, {\mathopen{}\left\{g, i\right\}\mathclose{}}, {\mathopen{}\left\{i, f\right\}\mathclose{}}
> \end{aligned}
> \tag{14}$$

> **NOTE:**
>
> **Example 6 (Drawing the Petersen graph)** [Figure 3](#fig-petersen) draws the [Petersen graph](#def-petersen-graph). The first row of [Equation 14](#eq-petersen-edges) is the outer pentagon, the last row is the star inside it, and the middle row holds the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) between them. The star’s edges cross, but a [planar graph](#def-planar-graph) can also be drawn with crossings.
>
> [![Ten vertices. Vertices a, b, c, d, and e are the corners of a large pentagon. Vertices f, g, h, i, and j are the points of a five-pointed star inside it, whose five edges cross each other. Five short edges join a to f, b to g, c to h, d to i, and e to j.](../images/graphs-petersen.svg)](../images/graphs-petersen.svg "Figure 3: The Petersen graph.")
>
> Figure 3: The [Petersen graph](#def-petersen-graph).

> **NOTE:**
>
> **Exercise 5 (Counting the edges of the Petersen graph)** Show that the bounds of [Theorem 3](#thm-planar-edge-bound) and [Theorem 4](#thm-triangle-free-edge-bound) both hold for the numbers of [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) of the [Petersen graph](#def-petersen-graph).

> **NOTE:**
>
> *Solution 5*.
>
> The [Petersen graph](#def-petersen-graph) has $n = 10$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and $m = 15$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges).
>
> - The bound of [Theorem 3](#thm-planar-edge-bound) is $3 \cdot 10 - 6 = 24$, and $15 \le 24$.
> - The bound of [Theorem 4](#thm-triangle-free-edge-bound) is $2 \cdot 10 - 4 = 16$, and $15 \le 16$.
>
> Every [planar graph](#def-planar-graph) that the theorems cover satisfies the bounds. A [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) that satisfies them may still not be [planar](#def-planar-graph). So counting edges does not settle whether the Petersen graph is planar.

> **NOTE:**
>
> **Theorem 5 (A graph is planar exactly when it contains no subdivision of** $K_5$ or $K_{3,3}$)  
>
> Let $G$ be a [simple graph](../chapters/graphs.llms.md#def-simple-graph). Then $G$ is [planar](#def-planar-graph) if and only if no [subgraph](../chapters/special-graphs.llms.md#def-subgraph) of $G$ is [isomorphic](../chapters/special-graphs.llms.md#def-isomorphism) to a [subdivision](#def-subdivision) of $K_5$ or of $K_{3,3}$. This result is called Kuratowski’s theorem [\[1, Theorem 17.2.6\]](#ref-koltun2008cs103x), [\[6\]](#ref-wikipedia_kuratowski_s_theorem).
>
> These notes use the theorem without proof.

> **NOTE:**
>
> TrevTutor states one direction of [Kuratowski’s theorem](#thm-kuratowski), that a [subdivision](#def-subdivision) of $K_5$ or $K_{3,3}$ inside a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) makes it nonplanar, and finds a subdivision of $K_5$ in an example in [Planar Graphs, from 5:55](https://www.youtube.com/watch?v=ETtXKpfBWNI&t=355s) (15 min) [\[3\]](#ref-trevtutorgraphs). The video rules out $K_{3,3}$ there because no [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) has [degree](../chapters/graphs.llms.md#def-degree) 3, but a vertex of higher degree can also be one of the six that $K_{3,3}$ needs, as in $K_{4,4}$.

> **NOTE:**
>
> **Example 7 (A subgraph of the Petersen graph)** [Figure 4](#fig-petersen-k33) takes the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{c, d\right\}\mathclose{}}$ and ${\mathopen{}\left\{g, j\right\}\mathclose{}}$ out of the [Petersen graph](#def-petersen-graph). The [subgraph](../chapters/special-graphs.llms.md#def-subgraph) that is left has six [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) of [degree](../chapters/graphs.llms.md#def-degree) 3: $a$, $h$, and $i$, drawn dark, and $b$, $e$, and $f$, drawn light.
>
> [![The drawing of the Petersen graph, with the edge from c to d and the edge from g to j dashed and pale. Vertices a, h, and i are filled dark blue, and vertices b, e, and f are filled light orange. Vertices c, d, g, and j are white, and each lies between one dark vertex and one light vertex.](../images/graphs-petersen-k33.svg)](../images/graphs-petersen-k33.svg "Figure 4: The Petersen graph without the two dashed edges.")
>
> Figure 4: The [Petersen graph](#def-petersen-graph) without the two dashed [edges](../chapters/graphs.llms.md#def-graph-vertices-edges).

> **NOTE:**
>
> **Example 8 (Dark and light vertices of the subgraph)** In the [subgraph](../chapters/special-graphs.llms.md#def-subgraph) of [Figure 4](#fig-petersen-k33), each dark [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) ($a$, $h$, or $i$) has an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) to each light vertex ($b$, $e$, or $f$), or a [path](../chapters/walks.llms.md#def-graph-path) to it through one white vertex ($c$, $d$, $g$, or $j$):
>
> - $a$ has edges to $b$, $e$, and $f$;
> - $h$ has an edge to $f$, and paths to $b$ through $c$ and to $e$ through $j$;
> - $i$ has an edge to $f$, and paths to $b$ through $g$ and to $e$ through $d$.

> **NOTE:**
>
> **Example 9 (The Petersen graph is not planar)** With the names of [Figure 4](#fig-petersen-k33), take the [complete bipartite graph](#def-complete-bipartite) $K_{3,3}$ with $a$, $h$, and $i$ on one side and $b$, $e$, and $f$ on the other. Four [edge subdivisions](#def-edge-subdivision) turn it into the [subgraph](../chapters/special-graphs.llms.md#def-subgraph) in that figure:
>
> - $c$ goes on the [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{h, b\right\}\mathclose{}}$, and $j$ on ${\mathopen{}\left\{h, e\right\}\mathclose{}}$;
> - $g$ goes on ${\mathopen{}\left\{i, b\right\}\mathclose{}}$, and $d$ on ${\mathopen{}\left\{i, e\right\}\mathclose{}}$.
>
> So the [Petersen graph](#def-petersen-graph) has a subgraph that is a [subdivision](#def-subdivision) of $K_{3,3}$, and the Petersen graph is not [planar](#def-planar-graph) by [Kuratowski’s theorem](#thm-kuratowski).

> **NOTE:**
>
> *Remark 2* (Every nonplanar graph contains $K_5$ or $K_{3,3}$ in a stretched form). [Corollary 2](#cor-k5-nonplanar) and [Corollary 3](#cor-k33-nonplanar) say that $K_5$ and $K_{3,3}$ are not [planar](#def-planar-graph). [Theorem 5](#thm-kuratowski) says that these two [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) are the only obstacles: every other [simple graph](../chapters/graphs.llms.md#def-simple-graph) that is not planar contains a [subdivision](#def-subdivision) of one of them.

# 5 Coloring planar graphs

> **NOTE:**
>
> **Corollary 4 (A simple planar graph has a vertex of degree at most 5)** Every [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) $G = (V, E)$ has a [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) whose [degree](../chapters/graphs.llms.md#def-degree) is at most 5 [\[1, Theorem 17.2.2(b)\]](#ref-koltun2008cs103x):
>
> $$\exists v \in V : \deg(v) \le 5.
> \tag{15}$$
>
> This result follows from [Theorem 3](#thm-planar-edge-bound).

> **NOTE:**
>
> *Proof*. Let $G$ have $n$ [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and $m$ [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). If $n \le 2$, every vertex has degree at most 1, since $G$ is [simple](../chapters/graphs.llms.md#def-simple-graph).
>
> Suppose $n \ge 3$. By the [handshake theorem](../chapters/graphs.llms.md#thm-handshake) and [Theorem 3](#thm-planar-edge-bound),
>
> $$\begin{aligned}
> \sum_{v \in V} \deg(v) &= 2m
> \\&\le 2\mathopen{}\left(3n - 6\right)\mathclose{}
> \\&= 6n - 12.
> \end{aligned}
> \tag{16}$$
>
> If every vertex had degree at least 6, the sum would be at least $6n$, and $6n \le 6n - 12$ is false. So some vertex has degree at most 5.

> **NOTE:**
>
> **Theorem 6 (Every simple planar graph is 6-colorable)** Every [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) $G$ is [6-colorable](../chapters/coloring-matchings.llms.md#def-coloring) [\[1, Theorem 17.3.1\]](#ref-koltun2008cs103x), so its [chromatic number](../chapters/coloring-matchings.llms.md#def-chromatic-number) satisfies
>
> $$\chi(G) \le 6.
> \tag{17}$$

> **NOTE:**
>
> *Proof*. The proof is by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on the number $n$ of [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) of $G$.
>
> If $n = 1$, then $G$ has no [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), since it has no [loops](../chapters/graphs.llms.md#def-graph-loop), and giving its vertex color 1 is a [6-coloring](../chapters/coloring-matchings.llms.md#def-coloring).
>
> Suppose $n \ge 1$, and that every [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) with $n$ vertices is 6-colorable. Let $G$ be a simple planar graph with $n + 1$ vertices. By [Corollary 4](#cor-planar-degree-five), $G$ has a vertex $v$ with $\deg(v) \le 5$. Let $G'$ be the [subgraph](../chapters/special-graphs.llms.md#def-subgraph) left after removing $v$ and the edges that have $v$ as an endpoint. $G'$ is simple, and it is planar, since erasing $v$ and its edges from a plane drawing of $G$ leaves a plane drawing of $G'$.

> **NOTE:**
>
> *Proof* (continued). As before, $G'$ is left after removing from $G$ a [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $v$ of [degree](../chapters/graphs.llms.md#def-degree) at most 5, with its [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). $G'$ is a [simple](../chapters/graphs.llms.md#def-simple-graph) [planar graph](#def-planar-graph) with one vertex fewer than $G$, so the [induction hypothesis](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) gives $G'$ a [6-coloring](../chapters/coloring-matchings.llms.md#def-coloring) $c'$. Give each vertex other than $v$ its color in $c'$. The vertex $v$ has at most 5 [neighbors](../chapters/graphs.llms.md#def-adjacent), which use at most 5 of the 6 colors, so some color is used by none of them, and $v$ gets that color. Every edge of $G$ either lies in $G'$, where $c'$ colors its ends differently, or joins $v$ to a neighbor, whose color differs from the color of $v$. So this is a 6-coloring of $G$.

> **NOTE:**
>
> *Remark 3* (Four colors are enough). [Theorem 6](#thm-six-color) is not the best bound. Heawood proved in 1890 that 5 colors are enough for every simple planar graph, and Appel and Haken proved that 4 colors are enough, with a proof that used a computer to check a long list of cases [\[1, Sec. 17.3\]](#ref-koltun2008cs103x). No proof of the four color theorem is known that does without a computer [\[1, Sec. 17.3\]](#ref-koltun2008cs103x). Four colors are sometimes needed: $K_4$ is planar ([Figure 1](#fig-k4-plane)), and its [chromatic number](../chapters/coloring-matchings.llms.md#def-chromatic-number) is 4 ([Example: Chromatic numbers of](../chapters/coloring-matchings.llms.md#exm-chromatic-number) $K_4$ and $C_5$).

> **NOTE:**
>
> - [MATH 564, Graph Theory](https://catalog.wwu.edu/preview_course_nopop.php?catoid=23&coid=164404) at Western Washington University is a graduate course on [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges), [trees](../chapters/trees.llms.md#def-tree), [Eulerian circuits](../chapters/euler-hamiltonian.llms.md#def-euler-circuit), [Hamiltonian cycles](../chapters/euler-hamiltonian.llms.md#def-hamiltonian-cycle), and the genus of a graph, which measures how far the graph is from being [planar](#def-planar-graph).

# Definitions on this page

- [Definition 1 (Planar graph)](#def-planar-graph)
- [Definition 2 (Face)](#def-face)
- [Definition 3 (Complete bipartite graph)](#def-complete-bipartite)
- [Definition 4 (Edge subdivision)](#def-edge-subdivision)
- [Definition 5 (Subdivision of a graph)](#def-subdivision)
- [Definition 6 (Petersen graph)](#def-petersen-graph)

# References

\[1\]

V. Koltun, “Discrete structures lecture notes.” Stanford University, CS 103X, 2008. Available: <https://web.stanford.edu/class/cs103x/cs103x-notes.pdf>

\[2\]

Wiktionary contributors, “Planar graph — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/planar_graph>

\[3\]

TrevTutor, “Discrete math (counting, recurrence relations, generating functions, probability, graph theory).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLDDGPdw7e6Aj0amDsYInT_8p6xTSTGEi2>

\[4\]

Wiktionary contributors, “Petersen graph — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/Petersen_graph>

\[5\]

Wikipedia contributors, “Petersen graph — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Petersen_graph>

\[6\]

Wikipedia contributors, “Kuratowski’s theorem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Kuratowski%27s_theorem>

Back to top
