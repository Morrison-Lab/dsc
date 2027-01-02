# Euler Circuits and Hamiltonian Cycles

Code

Circuits that use each edge once, and cycles that visit each vertex once

Published

Last modified: 2027-01-02 02:19:10 (PST)

> **NOTE:**
>
> Euler circuits and trails and Hamiltonian cycles follow the course calendar, with the definitions cited with them. The examples, the exercises and the proofs are new.

# 1 Euler circuits and trails

> **NOTE:**
>
> **Exercise 1 (Drawing an envelope)** Can you draw [Figure 1](#fig-envelope) without lifting your pencil from the paper and without drawing any line twice?
>
> [![Five points: v at the bottom left, w at the bottom right, x at the top left, y at the top right, and z above them in the middle. Lines join v to w, v to x, w to y and x to y, forming a square, plus the two diagonals v to y and w to x, and the roof lines x to z and y to z.](../images/graphs-envelope.png)](../images/graphs-envelope.png "Figure 1: An envelope: a square with both diagonals and a roof.")
>
> Figure 1: An envelope: a square with both diagonals and a roof.

> **NOTE:**
>
> *Solution 1*. Yes. Start at $v$ and follow
>
> $$v, w, x, v, y, x, z, y, w.$$
>
> This draws each of the eight lines once: ${\mathopen{}\left\{v, w\right\}\mathclose{}}$, ${\mathopen{}\left\{w, x\right\}\mathclose{}}$, ${\mathopen{}\left\{x, v\right\}\mathclose{}}$, ${\mathopen{}\left\{v, y\right\}\mathclose{}}$, ${\mathopen{}\left\{y, x\right\}\mathclose{}}$, ${\mathopen{}\left\{x, z\right\}\mathclose{}}$, ${\mathopen{}\left\{z, y\right\}\mathclose{}}$ and ${\mathopen{}\left\{y, w\right\}\mathclose{}}$. It is a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)) that uses every edge of the graph.

> **NOTE:**
>
> **Definition 1 (Euler circuit)** An **[Euler circuit](https://en.wikipedia.org/wiki/Euler_circuit)** of a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) [\[1\]](#ref-wikipedia_eulerian_path) is a circuit ([Definition: Circuit](../chapters/walks.llms.md#def-circuit)) that contains every edge of the graph. Since a circuit is a trail, it contains each edge exactly once.

> **NOTE:**
>
> **Example 1 (An Euler circuit)**  
>
> In the graph $T$ of [Figure](../chapters/walks.llms.md#fig-triangles),
>
> $$1, 2, 3, 4, 5, 6, 7, 5, 3, 1$$
>
> is an Euler circuit ([Definition 1](#def-euler-circuit)): it is a circuit that goes from 1 to 5 along two edges of the left triangle and two edges of the middle triangle, around the whole right triangle back to 5, and back to 1 along the third edge of the middle triangle and the third edge of the left triangle, so it uses each of the nine edges once.

> **NOTE:**
>
> **Example 2 (Drawing an Euler circuit)**  
>
> [Figure 2](#fig-triangles-euler) draws the [Euler circuit](#def-euler-circuit) of [Example 1](#exm-euler-examples). Every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) has exactly one number.
>
> [![Three triangles in a row, with every line thick and numbered. The numbers go 1 from 1 to 2, 2 from 2 to 3, 3 from 3 to 4, 4 from 4 to 5, 5 from 5 to 6, 6 from 6 to 7, 7 from 7 to 5, 8 from 5 to 3, and 9 from 3 back to 1.](../images/graphs-triangles-euler.svg)](../images/graphs-triangles-euler.svg "Figure 2: An Euler circuit of the graph T of three triangles in a row. The numbers on the edges give their order, and the circuit starts and ends at the vertex labeled 1.")
>
> Figure 2: An [Euler circuit](#def-euler-circuit) of the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $T$ of three triangles in a row. The numbers on the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) give their order, and the [circuit](../chapters/walks.llms.md#def-circuit) starts and ends at the [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) labeled $1$.

> **NOTE:**
>
> **Definition 2 (Euler trail)** An **[Euler trail](https://en.wikipedia.org/wiki/Euler_trail)** of a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) [\[1\]](#ref-wikipedia_eulerian_path) is a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)) from a vertex $u$ to a different vertex $v$ that contains every edge of the graph.

> **NOTE:**
>
> **Example 3 (An Euler trail)** The [walk](../chapters/walks.llms.md#def-walk) $v, w, x, v, y, x, z, y, w$ of [Solution 1](#sol-envelope) is an [Euler trail](#def-euler-trail) from $v$ to $w$ of the envelope [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) of [Figure 1](#fig-envelope).

> **NOTE:**
>
> **Example 4 (Drawing an Euler trail)**  
>
> [Figure 3](#fig-envelope-euler) draws the [Euler trail](#def-euler-trail) of [Example 3](#exm-euler-trail-example). Every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) has exactly one number, and the [trail](../chapters/walks.llms.md#def-trail) ends at a different [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) from the one where it starts.
>
> [![The envelope: a square with v and w at the bottom and x and y at the top, both diagonals, and a roof point z. Every line is thick and numbered: 1 from v to w, 2 from w to x, 3 from x to v, 4 from v to y, 5 from y to x, 6 from x to z, 7 from z to y, and 8 from y to w.](../images/graphs-envelope-euler.svg)](../images/graphs-envelope-euler.svg "Figure 3: An Euler trail of the envelope graph. Following the edges from 1 to 8 starts at v and ends at w.")
>
> Figure 3: An [Euler trail](#def-euler-trail) of the envelope [graph](../chapters/graphs.llms.md#def-graph-vertices-edges). Following the [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) from 1 to 8 starts at $v$ and ends at $w$.

> **NOTE:**
>
> **Lemma 1 (Ends of the edges of a trail)** Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)) in a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)), and let $w$ be a vertex. Count the ends at $w$ of the edges $e_1, \ldots, e_n$, as in the proof of [Theorem: The handshake theorem](../chapters/graphs.llms.md#thm-handshake).
>
> - If the trail starts and ends at the same vertex, $v_0 = v_n$, then the count is even.
> - If $v_0 \ne v_n$, then the count is odd for $w = v_0$ and for $w = v_n$, and even for every other $w$.

> **NOTE:**
>
> *Proof*. First take a [trail](../chapters/walks.llms.md#def-trail) with no [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). It starts and ends at the same [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges), and the count is 0, which is even.
>
> Now take a trail with at least one edge.
>
> The edge $e_i$ has one end at $v_{i - 1}$ and its other end at $v_i$, both at the same vertex when $e_i$ is a loop. The edges $e_1, \ldots, e_n$ are all different, so no end is counted twice.

> **NOTE:**
>
> *Proof* (continued).
>
> Let $k$ be the number of indices $i$ with $1 \le i \le n - 1$ and $v_i = w$, and write $[P]$ for 1 if $P$ is true and 0 if $P$ is false. The ends at $v_{i - 1}$, for $i = 1, \ldots, n$, give $k + [v_0 = w]$ ends at $w$, and the ends at $v_i$, for $i = 1, \ldots, n$, give $k + [v_n = w]$ ends at $w$. So the count is
>
> $$2k + [v_0 = w] + [v_n = w].$$
>
> If $v_0 = v_n$, the last two terms are equal, so the count is even. If $v_0 \ne v_n$, the last two terms add up to 1 when $w$ is $v_0$ or $v_n$, and to 0 otherwise.

> **NOTE:**
>
> **Lemma 2 (A trail that cannot go on)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) in which every vertex has even degree ([Definition: Degree](../chapters/graphs.llms.md#def-degree)). Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be a trail ([Definition: Trail](../chapters/walks.llms.md#def-trail)) in $G$ with $n \ge 1$ that cannot be extended: every edge with endpoint $v_n$ is one of $e_1, \ldots, e_n$. Then $v_n = v_0$, so the trail is a circuit ([Definition: Circuit](../chapters/walks.llms.md#def-circuit)).

> **NOTE:**
>
> *Proof*. Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that $v_n \ne v_0$. By [Lemma 1](#lem-trail-ends), the edges of the trail have an odd number of ends at $v_n$. The degree $\deg(v_n)$ is the number of ends at $v_n$ of all the edges of $G$, and it is even. So some end at $v_n$ belongs to an edge that is not in the trail. That edge has endpoint $v_n$ and is not one of $e_1, \ldots, e_n$, which contradicts the assumption that the trail cannot be extended.

> **NOTE:**
>
> **Theorem 1 (Euler circuits and even degrees)** Let $G$ be a connected graph ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) with at least one edge. Then $G$ has an Euler circuit ([Definition 1](#def-euler-circuit)) if and only if every vertex of $G$ has even degree ([Definition: Degree](../chapters/graphs.llms.md#def-degree)).

> **NOTE:**
>
> *Proof*. **Only if.** Let $C$ be an Euler circuit, and let $w$ be a vertex. Every edge of $G$ is an edge of $C$, so the ends at $w$ of the edges of $C$ are all the ends at $w$, and there are $\deg(w)$ of them. By [Lemma 1](#lem-trail-ends), that number is even.
>
> **If.** Suppose every vertex has even degree. A trail has at most ${\mathopen{}\left|E\right|\mathclose{}}$ edges, since its edges are all different. So, given an edge and one of its endpoints, there is a trail of greatest length among the trails that start at that endpoint with that edge. That trail cannot be extended, so it is a circuit, by [Lemma 2](#lem-stuck-trail). So $G$ has at least one circuit. Let $C$ be a circuit $v_0, e_1, v_1, \ldots, e_n, v_n$ of greatest length in $G$. Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that some edge $h$ is not in $C$.
>
> *Some edge that is not in* $C$ has an endpoint on $C$. Let $y$ be an endpoint of $h$. If $y$ is a vertex of $C$, take $g = h$. Otherwise, since $G$ is connected, there is a path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) $y = w_0, w_1, \ldots, w_m = v_0$, by [Theorem: A shortest walk is a path](../chapters/walks.llms.md#thm-walk-path). Let $j$ be the smallest index with $w_j$ a vertex of $C$, so that $j \ge 1$. Let $g$ be the edge of the path between $w_{j - 1}$ and $w_j$. It is not in $C$, since its endpoint $w_{j - 1}$ is not a vertex of $C$, and its endpoint $w_j$ is a vertex of $C$.
>
> *A circuit outside* $C$. Let $H$ be the graph with the vertices of $G$ and the edges of $G$ that are not in $C$. By [Lemma 1](#lem-trail-ends), the edges of $C$ have an even number of ends at each vertex, so every vertex has even degree in $H$ too. The edge $g$ is in $H$ and has an endpoint $v_k$ on $C$. As in the first paragraph, a trail of greatest length in $H$ that starts at $v_k$ with the edge $g$ is a circuit $D$ in $H$, from $v_k$ to $v_k$, by [Lemma 2](#lem-stuck-trail).
>
> *A longer circuit.* Follow $C$ from $v_0$ to $v_k$, then go around $D$ back to $v_k$, then follow the rest of $C$ to $v_n$. This is a walk from $v_0$ to $v_0$. No edge repeats in it, since $C$ and $D$ are trails with no common edge, so it is a circuit. Its length is the length of $C$ plus the length of $D$, which is greater than the length of $C$. That contradicts the choice of $C$. So $C$ contains every edge, and it is an Euler circuit.

> **NOTE:**
>
> Trefor Bazett solves the seven bridges of Konigsberg with Euler paths in [Euler Paths & the 7 Bridges of Konigsberg](https://www.youtube.com/watch?v=dSK5jTEe-AM) (6 min) [\[2\]](#ref-bazettdiscrete).

> **NOTE:**
>
> **Example 5 (No walk over each bridge once)** The people of Königsberg asked whether they could walk through the city, cross each bridge exactly once, and come back to where they started. In 1736, Leonhard Euler showed that they could not [\[3\]](#ref-wikipedia_seven_bridges_of_konigsberg). In the graph of [Example: The graph of the bridges of Königsberg](../chapters/graphs.llms.md#exm-konigsberg), such a walk is an Euler circuit ([Definition 1](#def-euler-circuit)). The graph is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)), since $D$ is adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) to $A$, $B$ and $C$. The degrees are
>
> $$\deg(A) = 5, \quad \deg(B) = 3, \quad \deg(C) = 3, \quad \deg(D) = 3,$$
>
> all odd, so the graph has no Euler circuit, by [Theorem 1](#thm-euler-circuit).

> **NOTE:**
>
> **Theorem 2 (Euler trails and odd degrees)** Let $G$ be a connected graph ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)), and let $u$ and $v$ be different vertices of $G$. Then $G$ has an Euler trail ([Definition 2](#def-euler-trail)) from $u$ to $v$ if and only if $u$ and $v$ have odd degree ([Definition: Degree](../chapters/graphs.llms.md#def-degree)) and every other vertex has even degree.

> **NOTE:**
>
> *Proof*. Let $G'$ be the graph $G$ with one new edge $h$ with endpoints $u$ and $v$. It may be parallel ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)) to an edge of $G$. $G'$ is connected, and has at least one edge. The edge $h$ adds 1 to the degrees of $u$ and $v$, and changes no other degree. So the condition on the degrees in $G$ says exactly that every vertex has even degree in $G'$.
>
> **Only if.** Let $u = v_0, e_1, \ldots, e_n, v_n = v$ be an Euler trail of $G$. Adding $h$ at the end gives the circuit $v_0, e_1, \ldots, e_n, v, h, u$ in $G'$, which contains every edge of $G'$. So every vertex has even degree in $G'$, by [Theorem 1](#thm-euler-circuit).
>
> **If.** Every vertex has even degree in $G'$, so $G'$ has an Euler circuit, by [Theorem 1](#thm-euler-circuit), and $h$ is one of its edges. A circuit can start at any of its vertices: moving the part before a vertex to the end gives a circuit with the same edges. Reading a circuit backward gives a circuit with the same edges, so we may assume that the Euler circuit crosses $h$ from $v$ to $u$. So $G'$ has an Euler circuit that starts at $v$ with the edge $h$, as $v, h, u, \ldots, v$. Leaving out $v$ and $h$ at the start gives a trail from $u$ to $v$ that contains every edge of $G$.

> **NOTE:**
>
> **Example 6 (Where an Euler trail can start)**  
>
> - The envelope graph ([Figure 1](#fig-envelope)) is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)), since $x$ is adjacent ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) to $v$, $w$, $y$ and $z$. In it, $\deg(v) = \deg(w) = 3$, $\deg(x) = \deg(y) = 4$ and $\deg(z) = 2$. By [Theorem 2](#thm-euler-trail), every Euler trail goes from $v$ to $w$ or from $w$ to $v$. A drawing of the envelope that starts at $x$ without lifting the pencil cannot draw every line once.
> - The office graph ([Figure](../chapters/graphs.llms.md#fig-office)) is connected ([Example: Connected or not](../chapters/walks.llms.md#exm-connected)) and has four vertices of odd degree, $b$, $c$, $d$ and $e$ ([Solution](../chapters/graphs.llms.md#sol-degree-sum)), so it has neither an Euler trail nor an Euler circuit.
> - The bridge graph ([Example: The graph of the bridges of Königsberg](../chapters/graphs.llms.md#exm-konigsberg)) is connected ([Example 5](#exm-konigsberg-euler)) and has four vertices of odd degree, so there is no walk that crosses each bridge once, even one that ends away from where it started.

# 2 Hamiltonian cycles

> **NOTE:**
>
> **Exercise 2 (A tour of the office)** A technician walks along the cables of the office ([Figure](../chapters/graphs.llms.md#fig-office)), visits every computer once, and comes back to where she started. Is that possible?

> **NOTE:**
>
> *Solution 2*. Yes. She can walk $a, b, d, f, e, c, a$, around the outside of [Figure](../chapters/graphs.llms.md#fig-office). This is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)) that contains every vertex of the office graph.

> **NOTE:**
>
> **Definition 3 (Hamiltonian cycle)** A **[Hamiltonian cycle](https://en.wiktionary.org/wiki/Hamiltonian_cycle)** of a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) [\[4\]](#ref-wikipedia_hamiltonian_path) is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)) that contains every vertex of the graph.

> **NOTE:**
>
> **Example 7 (A Hamiltonian cycle of the office graph)** [Figure 4](#fig-office-hamiltonian) draws the [Hamiltonian cycle](#def-hamiltonian-cycle) that [Solution 2](#sol-office-tour) found.
>
> [![The office graph: a on the left, b and d along the top, c and e along the bottom, and f on the right. Thick numbered lines go around the outside: 1 from a to b, 2 from b to d, 3 from d to f, 4 from f to e, 5 from e to c, and 6 from c back to a. The lines from b to c and from d to e are thin.](../images/graphs-office-hamiltonian.svg)](../images/graphs-office-hamiltonian.svg "Figure 4: The Hamiltonian cycle a, b, d, f, e, c, a of the office graph, with its edges numbered in order. It visits every vertex and does not use the two thin edges.")
>
> Figure 4: The [Hamiltonian cycle](#def-hamiltonian-cycle) $a, b, d, f, e, c, a$ of the office [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with its [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) numbered in order. It visits every [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) and does not use the two thin edges.

> **NOTE:**
>
> **Example 8 (Euler without Hamilton, and Hamilton without Euler)**  
>
> - The office graph has a Hamiltonian cycle ([Definition 3](#def-hamiltonian-cycle)), by [Solution 2](#sol-office-tour), and no Euler circuit ([Definition 1](#def-euler-circuit)), by [Example 6](#exm-euler-trail).
> - The graph $T$ of [Figure](../chapters/walks.llms.md#fig-triangles) has an Euler circuit, by [Example 1](#exm-euler-examples), and no Hamiltonian cycle. Suppose, for contradiction, that $T$ had a Hamiltonian cycle. Start it at 3, which a cycle visits only once before it comes back. Leaving out 3 at both ends leaves a walk through the other six vertices that never visits 3. Somewhere along that walk, a vertex of ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$ and a vertex of ${\mathopen{}\left\{4, 5, 6, 7\right\}\mathclose{}}$ come next to each other, so an edge joins them. But every edge with an endpoint in ${\mathopen{}\left\{1, 2\right\}\mathclose{}}$ has its other endpoint in ${\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$.

> **NOTE:**
>
> *Remark 1* (No simple test for Hamiltonian cycles). [Theorem 1](#thm-euler-circuit) decides whether a connected graph has an Euler circuit by looking at its degrees, which takes one pass through an adjacency list. No test like that is known for Hamiltonian cycles ([Definition 3](#def-hamiltonian-cycle)). Deciding whether a graph has one is an NP-complete problem [\[5\]](#ref-wikipedia_hamiltonian_path_problem): no algorithm is known that decides it in a number of steps bounded by a polynomial in the number of vertices.

# Definitions on this page

- [Definition 1 (Euler circuit)](#def-euler-circuit)
- [Definition 2 (Euler trail)](#def-euler-trail)
- [Definition 3 (Hamiltonian cycle)](#def-hamiltonian-cycle)

# References

\[1\]

Wikipedia contributors, “Eulerian path — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Eulerian_path>

\[2\]

T. Bazett, “Discrete math (full course: Sets, logic, proofs, probability, graph theory, etc).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLHXZ9OQGMqxersk8fUxiUMSIx0DBqsKZS>

\[3\]

Wikipedia contributors, “Seven bridges of Königsberg — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg>

\[4\]

Wikipedia contributors, “Hamiltonian path — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Hamiltonian_path>

\[5\]

Wikipedia contributors, “Hamiltonian path problem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Hamiltonian_path_problem>

Back to top
