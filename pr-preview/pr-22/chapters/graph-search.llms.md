# Graph Search

Code

Graphs in Racket, breadth-first search and depth-first search

Published

Last modified: 2026-12-10 19:09:46 (PST)

> **NOTE:**
>
> The pseudocode for breadth-first and depth-first search, and the use of a queue and of recursion in them, follow the course’s handout on graph extensions. The examples, the exercises, the Racket functions and the proofs are new.

# 1 Graphs in Racket

> **NOTE:**
>
> **Exercise 1 (Looking up a vertex)** In Racket, the adjacency list of the office graph ([Example: Two adjacency lists](../chapters/special-graphs.llms.md#exm-adjacency-list)) can be stored as a list with one list for each vertex, which starts with the vertex and goes on with its neighbors:
>
> ``` racket
> (define office
>   '((a b c)
>     (b a c d)
>     (c a b e)
>     (d b e f)
>     (e c d f)
>     (f d e)))
> ```
>
> The quote `'` makes Racket read what follows as data, so `'(a b c)` is the same list as `(list 'a 'b 'c)`. `(assoc x L)` returns the first element of the list `L` whose first element is `x`, and `#f` if there is none. What does `(assoc 'd office)` return?

> **NOTE:**
>
> *Solution 1*. It returns `'(d b e f)`, the element of `office` that starts with `d`. Its rest, `'(b e f)`, lists the neighbors of $d$ ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)).
>
> Racket returns the same values:
>
> ``` racket
> (assoc 'd office)
> ; '(d b e f)
> (rest (assoc 'd office))
> ; '(b e f)
> ```

> **NOTE:**
>
> **Example 1 (Neighbors and degrees in Racket)** With `office` as in [Exercise 1](#exr-racket-assoc), these functions return the neighbors ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) and the degree ([Definition: Degree](../chapters/graphs.llms.md#def-degree)) of a vertex of a graph with no loops or parallel edges:
>
> ``` racket
> (define (neighbors G v)
>   (rest (assoc v G)))
>
> (define (degree G v)
>   (length (neighbors G v)))
> ```
>
> For the vertex $b$:
>
> ``` racket
> (neighbors office 'b)
> ; '(a c d)
> (degree office 'b)
> ; 3
> ```
>
> `(for/sum ([x L]) body)` adds up the values of `body` for each element `x` of the list `L`, so this chunk adds up the degrees of the six vertices. By [Theorem: The handshake theorem](../chapters/graphs.llms.md#thm-handshake), that sum is $2 {\mathopen{}\left|E\right|\mathclose{}}$:
>
> ``` racket
> (for/sum ([row office])
>   (degree office (first row)))
> ; 16
> ```

# 2 Breadth-first search

> **NOTE:**
>
> **Exercise 2 (The fewest cables)** A message goes from computer $a$ to computer $f$ in the office ([Figure](../chapters/graphs.llms.md#fig-office)). What is the smallest number of cables it can cross?

> **NOTE:**
>
> *Solution 2*. Three. The route $a, b, d, f$ crosses three cables. No route crosses fewer: $f$ is not a neighbor ([Definition: Adjacent vertices (neighbors)](../chapters/graphs.llms.md#def-adjacent)) of $a$, so one cable is not enough, and the neighbors of $a$ are $b$ and $c$, neither of which is a neighbor of $f$, so two cables are not enough.

> **NOTE:**
>
> **Definition 1 (Distance)** Let $u$ and $v$ be vertices of a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)), with a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $u$ to $v$. The **[distance](https://en.wiktionary.org/wiki/distance)** $\operatorname{dist}(u, v)$ from $u$ to $v$ ([Wikipedia contributors 2026c](#ref-wikipedia_distance_graph_theory)) is the smallest length of a walk from $u$ to $v$.

> **NOTE:**
>
> **Example 2 (Distances in the office graph)** In the office graph, the distances ([Definition 1](#def-graph-distance)) from $a$ are
>
> $$\operatorname{dist}(a, a) = 0, \quad
> \operatorname{dist}(a, b) = \operatorname{dist}(a, c) = 1, \quad
> \operatorname{dist}(a, d) = \operatorname{dist}(a, e) = 2, \quad
> \operatorname{dist}(a, f) = 3,$$
>
> where the last is [Solution 2](#sol-office-distance). [Figure 1](#fig-office-levels) draws the graph with the vertices in columns by their distance from $a$. Every edge joins two vertices in the same column or in columns next to each other. By [Theorem: A shortest walk is a path](../chapters/walks.llms.md#thm-walk-path), a shortest walk is a path, such as $a, b, d, f$.
>
> [![The office graph drawn in four columns labeled distance 0 to distance 3: a in the first column, b and c in the second, d and e in the third, and f in the fourth. Its edges are a to b, a to c, b to c, b to d, c to e, d to e, d to f and e to f.](../images/graphs-office-levels.png)](../images/graphs-office-levels.png "Figure 1: The office graph, with its vertices in columns by their distance from a.")
>
> Figure 1: The office graph, with its vertices in columns by their distance from $a$.

> **NOTE:**
>
> **Definition 2 (Queue)** A **[queue](https://en.wiktionary.org/wiki/queue)** ([Wikipedia contributors 2026d](#ref-wikipedia_queue_abstract_data_type)) is a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) that a program changes in only two ways: it adds an element to the back of the list, and it removes the element at the front. So the elements leave in the order in which they arrived, as people do from a line at a counter.

> **NOTE:**
>
> **Definition 3 (Breadth-first search)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), given by an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)), and let $s$ be a vertex of $G$. **[Breadth-first search](https://en.wiktionary.org/wiki/breadth-first_search)** ([Wikipedia contributors 2026a](#ref-wikipedia_breadth_first_search)) from $s$ is the algorithm ([Definition 4 in Expressions and Algorithms (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-algorithm)) `bfs`, written in the pseudocode of [Remark 1 in Loop Invariants (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#rem-pseudocode):
>
> ``` text
> procedure bfs(G, s)
>     mark s, and set dist[s] := 0
>     Q := a queue containing only s
>     while Q is not empty
>         v := remove the front of Q
>         for each vertex u in the list of v, in order
>             if u is not marked
>                 mark u, and set dist[u] := dist[v] + 1
>                 add u to the back of Q
> ```
>
> Here $Q$ is a queue ([Definition 2](#def-queue)), and `dist[u]` is a label that the algorithm gives to $u$ when it marks $u$.

> **NOTE:**
>
> **Example 3 (Breadth-first search in the office graph)** Run `bfs` ([Definition 3](#def-bfs)) on the office graph from $a$, with the adjacency list of [Example: Two adjacency lists](../chapters/special-graphs.llms.md#exm-adjacency-list). Each row of the table is one pass through the `while` loop:
>
> | Removed $v$ | Newly marked $u$, with `dist[u]` | $Q$ after the pass |
> |:-----------:|:--------------------------------:|:------------------:|
> |     $a$     |         $b$ (1), $c$ (1)         |       $b, c$       |
> |     $b$     |             $d$ (2)              |       $c, d$       |
> |     $c$     |             $e$ (2)              |       $d, e$       |
> |     $d$     |             $f$ (3)              |       $e, f$       |
> |     $e$     |               none               |        $f$         |
> |     $f$     |               none               |       empty        |
>
> When $b$ is removed, its list is $a, c, d$, but $a$ and $c$ are already marked, so only $d$ is new. The vertices leave $Q$ in the order $a, b, c, d, e, f$, which is one column of [Figure 1](#fig-office-levels) after another, and the labels `dist` are the distances from $a$ of [Example 2](#exm-office-distance).

> **NOTE:**
>
> **Theorem 1 (Breadth-first search finds distances)** Let $G$ and $s$ be as in [Definition 3](#def-bfs). Then `bfs(G, s)` stops. When it stops, a vertex $v$ is marked if and only if there is a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $s$ to $v$, and then $\texttt{dist}[v] = \operatorname{dist}(s, v)$ ([Definition 1](#def-graph-distance)).

> **NOTE:**
>
> *Proof*. Write $V$ for the vertex set of $G$.
>
> **It stops.** A vertex is added to $Q$ only when it is marked, and a marked vertex is never marked again, so at most ${\mathopen{}\left|V\right|\mathclose{}}$ vertices are ever added to $Q$. Each pass through the loop removes one of them, so there are at most ${\mathopen{}\left|V\right|\mathclose{}}$ passes.
>
> **Each label is the length of a walk.** We show, by induction ([Definition 1 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) on the order in which the vertices are marked, that for each marked $u$ there is a walk from $s$ to $u$ of length $\texttt{dist}[u]$. For $s$, the walk $s$ has length $0 = \texttt{dist}[s]$. Any other $u$ is marked in the pass that removes some $v$ from $Q$, where $v$ was marked earlier and $u$ is in the list of $v$. A walk from $s$ to $v$ of length $\texttt{dist}[v]$, followed by the edge from $v$ to $u$, is a walk from $s$ to $u$ of length $\texttt{dist}[v] + 1 = \texttt{dist}[u]$. So every marked vertex has a walk from $s$, and $\texttt{dist}[u] \ge \operatorname{dist}(s, u)$.
>
> **The labels leave** $Q$ in order. Let $I$ be the statement that, if $x_1, \ldots, x_k$ are the vertices in $Q$ from front to back, then
>
> $$\texttt{dist}[x_1] \le \texttt{dist}[x_2] \le \cdots \le \texttt{dist}[x_k] \le \texttt{dist}[x_1] + 1.$$
>
> $I$ is true at the first test of the loop, when $Q$ holds only $s$. Suppose $I$ is true at a test, and the pass removes $v = x_1$. The vertices $x_2, \ldots, x_k$ that remain have labels from $\texttt{dist}[v]$ to $\texttt{dist}[v] + 1$, in order, and every vertex added in the pass gets the label $\texttt{dist}[v] + 1$. So the labels are still in order, and the last is at most $\texttt{dist}[v] + 1$, which is at most the new first label plus 1. So $I$ is a loop invariant, by [Theorem 1 in Loop Invariants (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/loop-invariants.html#thm-loop-invariant). Every label in $Q$ after the pass is at least $\texttt{dist}[v]$, so the next vertex removed has a label at least $\texttt{dist}[v]$. So the vertices leave $Q$ with labels in nondecreasing order.
>
> **Each label is the distance.** We show, by strong induction ([Definition 2 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction)) on $k \ge 0$, that every vertex $v$ with a walk from $s$ and $\operatorname{dist}(s, v) = k$ is marked with $\texttt{dist}[v] \le k$. If $k = 0$, then $v = s$, which is marked with label 0. Let $k \ge 1$, and let $s = w_0, w_1, \ldots, w_k = v$ be a walk of length $k$ from $s$ to $v$. Then $w = w_{k - 1}$ has a walk of length $k - 1$ from $s$, so $\operatorname{dist}(s, w) \le k - 1$. By the induction hypothesis, $w$ is marked with $\texttt{dist}[w] \le k - 1$. Then $w$ was added to $Q$, so some pass removed it, since the loop runs until $Q$ is empty. That pass looks at $v$, which is in the list of $w$.
>
> - If $v$ is not marked yet, the pass marks it with $\texttt{dist}[v] = \texttt{dist}[w] + 1 \le k$.
> - If $v$ is already marked, then, since $v \ne s$, it was marked in an earlier pass that removed some $x$, with $\texttt{dist}[v] = \texttt{dist}[x] + 1$. Since $x$ left $Q$ before $w$, $\texttt{dist}[x] \le \texttt{dist}[w] \le k - 1$, so $\texttt{dist}[v] \le k$.
>
> So every vertex with a walk from $s$ is marked, and $\texttt{dist}[v] \le \operatorname{dist}(s, v) \le \texttt{dist}[v]$, by the second step.

> **NOTE:**
>
> **Example 4 (Breadth-first search in Racket)** This Racket version of `bfs` ([Definition 3](#def-bfs)) keeps the labels in a list of pairs `(list u d)`, one for each marked vertex $u$ with label $d$, so a vertex is marked when `assoc` ([Exercise 1](#exr-racket-assoc)) finds it in that list. It uses `neighbors` from [Example 1](#exm-racket-neighbors).
>
> ``` racket
> (define (unmarked vs dist)
>   (if (empty? vs)
>       empty
>       (if (assoc (first vs) dist)
>           (unmarked (rest vs) dist)
>           (cons (first vs) (unmarked (rest vs) dist)))))
>
> (define (label vs d)
>   (if (empty? vs)
>       empty
>       (cons (list (first vs) d) (label (rest vs) d))))
>
> (define (bfs-loop G queue dist)
>   (if (empty? queue)
>       dist
>       (let* ([v (first queue)]
>              [new (unmarked (neighbors G v) dist)]
>              [d (+ 1 (second (assoc v dist)))])
>         (bfs-loop G
>                   (append (rest queue) new)
>                   (append dist (label new d))))))
>
> (define (bfs G s)
>   (bfs-loop G (list s) (list (list s 0))))
> ```
>
> - `(unmarked vs dist)` keeps the vertices of the list `vs` that have no label yet.
> - `(label vs d)` pairs each vertex of `vs` with the label `d`.
> - `(let* ([x e] ...) body)` evaluates `e`, calls its value `x` inside the rest of the `let*`, and then evaluates `body`.
> - `(append L M)` is the list of the elements of `L` followed by those of `M`, so `(append (rest queue) new)` removes the front of the queue and adds the new vertices at the back.
>
> Each call of `bfs-loop` is one pass through the loop of [Definition 3](#def-bfs). From $a$, `bfs` returns the marks and labels of [Example 3](#exm-bfs-trace):
>
> ``` racket
> (bfs office 'a)
> ; '((a 0) (b 1) (c 1) (d 2) (e 2) (f 3))
> ```

# 3 Depth-first search

> **NOTE:**
>
> **Exercise 3 (Exploring as far as you can)** Explore the office graph ([Figure](../chapters/graphs.llms.md#fig-office)) from $a$ by these rules:
>
> - from the vertex you are at, go to the first vertex in its list ([Example: Two adjacency lists](../chapters/special-graphs.llms.md#exm-adjacency-list)) that you have not visited yet;
> - when every vertex in its list has been visited, go back to the vertex you came from, and go on from there.
>
> In what order do you visit the six vertices?

> **NOTE:**
>
> *Solution 3*. In the order $a, b, c, e, d, f$. From $a$, the first unvisited vertex in the list is $b$. From $b$, it is $c$, since $a$ has been visited. From $c$, it is $e$, since $a$ and $b$ have been visited. From $e$, it is $d$, and from $d$, it is $f$. In this graph you never have to go back before every vertex is visited.

> **NOTE:**
>
> **Definition 4 (Depth-first search)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) or a directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) with no parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), given by an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)), and let $s$ be a vertex of $G$. **[Depth-first search](https://en.wiktionary.org/wiki/depth-first_search)** ([Wikipedia contributors 2026b](#ref-wikipedia_depth_first_search)) from $s$ is the recursive algorithm ([Definition 9 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-algorithm)) `dfs`, called as `dfs(G, s)` with no vertex marked:
>
> ``` text
> procedure dfs(G, v)
>     mark v
>     for each vertex u in the list of v, in order
>         if u is not marked
>             dfs(G, u)
> ```
>
> All the calls share the same marks.

> **NOTE:**
>
> **Example 5 (Depth-first search in three triangles)** Run `dfs` ([Definition 4](#def-dfs)) on the graph $T$ of [Figure](../chapters/walks.llms.md#fig-triangles) from 3, with each list of neighbors in increasing order. Each call is indented under the call that made it:
>
> ``` text
> dfs(T, 3)         marks 3; its list is 1, 2, 4, 5
>   dfs(T, 1)       marks 1; its list is 2, 3
>     dfs(T, 2)     marks 2; 1 and 3 are marked, so it returns
>                   back in dfs(T, 1): 3 is marked, so it returns
>                   back in dfs(T, 3): 2 is marked, so it goes on to 4
>   dfs(T, 4)       marks 4; its list is 3, 5
>     dfs(T, 5)     marks 5; its list is 3, 4, 6, 7
>       dfs(T, 6)   marks 6; its list is 5, 7
>         dfs(T, 7) marks 7; 5 and 6 are marked, so it returns
> ```
>
> After `dfs(T, 7)` returns, every remaining vertex in every list is marked, so each call returns in turn. The vertices are marked in the order $3, 1, 2, 4, 5, 6, 7$. After it marks 2, the search goes back up to 3 before it goes on to 4, unlike the exploration of the office graph in [Solution 3](#sol-follow-first).

> **NOTE:**
>
> **Theorem 2 (Depth-first search finds what can be reached)** Let $G$ and $s$ be as in [Definition 4](#def-dfs). Then `dfs(G, s)` stops, and it marks exactly the vertices $v$ for which there is a walk ([Definition: Walk](../chapters/walks.llms.md#def-walk)) from $s$ to $v$.

> **NOTE:**
>
> *Proof*. **It stops.** Each call `dfs(G, u)` is made only when $u$ is not marked, and it marks $u$ first, so there is at most one call for each vertex. Each call goes once through a finite list.
>
> **Only vertices with a walk from** $s$ are marked. The call `dfs(G, u)` is either the first call, with $u = s$, or is made by a call `dfs(G, v)` with $u$ in the list of $v$, so that there is an edge from $v$ to $u$. By induction ([Definition 1 in Mathematical Induction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) on the order of the calls, each marked vertex has a walk from $s$: a walk from $s$ to $v$ followed by the edge from $v$ to $u$ is a walk from $s$ to $u$.
>
> **Every vertex with a walk from** $s$ is marked. Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that some vertex $v$ with a walk $s = w_0, w_1, \ldots, w_k = v$ is not marked. Let $i$ be the smallest index with $w_i$ not marked. Then $i \ge 1$, since $s$ is marked, and $w_{i - 1}$ is marked, so the call to `dfs` on $w_{i - 1}$ was made. That call looks at $w_i$, which is in the list of $w_{i - 1}$. Either $w_i$ is marked already, or the call to `dfs` on $w_i$ marks it. Either way $w_i$ is marked, which contradicts the choice of $i$.

> **NOTE:**
>
> **Corollary 1 (Testing whether a graph is connected)** Let $G$ be a graph ([Definition: Graph](../chapters/graphs.llms.md#def-graph-vertices-edges)) with no parallel edges, and let $s$ be any vertex of $G$. Then $G$ is connected ([Definition: Connected graph](../chapters/walks.llms.md#def-connected)) if and only if `dfs(G, s)` ([Definition 4](#def-dfs)) marks every vertex of $G$.

> **NOTE:**
>
> *Proof*. **Only if.** If $G$ is connected, every vertex has a walk from $s$, so every vertex is marked, by [Theorem 2](#thm-dfs-reachable).
>
> **If.** Suppose every vertex is marked, and let $u$ and $v$ be vertices. By [Theorem 2](#thm-dfs-reachable), there are walks from $s$ to $u$ and from $s$ to $v$. The edges of $G$ have no direction, so the walk from $s$ to $u$, read backward, is a walk from $u$ to $s$. Following it with the walk from $s$ to $v$ gives a walk from $u$ to $v$. So $G$ is connected.

> **NOTE:**
>
> **Example 6 (Is the office still connected?)** `dfs` ([Definition 4](#def-dfs)) from $a$ marks all six vertices of the office graph ([Solution 3](#sol-follow-first)), so the office graph is connected, by [Corollary 1](#cor-dfs-connected). In the graph $H$ of [Exercise: Two cut cables](../chapters/walks.llms.md#exr-cut-cables), `dfs` from $a$ marks only $a$, $b$ and $c$, so $H$ is not connected, as [Solution](../chapters/walks.llms.md#sol-cut-cables) found by hand. [Theorem 1](#thm-bfs-distance) shows that `bfs` ([Definition 3](#def-bfs)) marks the same vertices as `dfs`, so `bfs` can test connectedness too.

> **NOTE:**
>
> **Example 7 (Depth-first search in Racket)** In Racket, `dfs` ([Definition 4](#def-dfs)) can return the list of marked vertices, in the order in which they were marked. Two functions call each other: `dfs-from` marks `v` and goes through its neighbors, and `dfs-each` goes through a list `vs` of vertices, calling `dfs-from` on each one that is not marked yet. It uses `neighbors` from [Example 1](#exm-racket-neighbors).
>
> ``` racket
> (define (dfs-from G v marked)
>   (dfs-each G (neighbors G v) (append marked (list v))))
>
> (define (dfs-each G vs marked)
>   (if (empty? vs)
>       marked
>       (if (member (first vs) marked)
>           (dfs-each G (rest vs) marked)
>           (dfs-each G (rest vs) (dfs-from G (first vs) marked)))))
>
> (define (dfs G s)
>   (dfs-from G s empty))
> ```
>
> With the graph $T$ of [Figure](../chapters/walks.llms.md#fig-triangles) stored as
>
> ``` racket
> (define triangles
>   '((1 2 3)
>     (2 1 3)
>     (3 1 2 4 5)
>     (4 3 5)
>     (5 3 4 6 7)
>     (6 5 7)
>     (7 5 6)))
> ```
>
> `(dfs triangles 3)` returns the order of [Example 5](#exm-dfs-trace), and `(dfs office 'a)` returns the order of [Solution 3](#sol-follow-first):
>
> ``` racket
> (dfs triangles 3)
> ; '(3 1 2 4 5 6 7)
> (dfs office 'a)
> ; '(a b c e d f)
> ```

> **NOTE:**
>
> *Remark 1* (Further reading). These free textbooks cover the same graphs with more examples and exercises:
>
> - Oscar Levin’s [*Discrete Mathematics: An Open Introduction*](https://discrete.openmathbooks.org/dmoi4.html), Chapter 2, covers graph theory, including Euler paths, coloring and matching.
> - James Aspnes’s [*Notes on Discrete Mathematics*](http://www.cs.yale.edu/homes/aspnes/classes/202/notes.pdf), for Yale’s CPSC 202, cover graphs in Chapter 10.
> - Alan Doerr and Kenneth Levasseur’s [*Applied Discrete Structures*](https://discretemath.org/) covers graphs in Chapter 9, with computations in SageMath.

# Definitions on this page

- [Definition 1 (Distance)](#def-graph-distance)
- [Definition 2 (Queue)](#def-queue)
- [Definition 3 (Breadth-first search)](#def-bfs)
- [Definition 4 (Depth-first search)](#def-dfs)

# References

Wikipedia contributors. 2026a. *Breadth-First Search — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Breadth-first_search>.

Wikipedia contributors. 2026b. *Depth-First Search — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Depth-first_search>.

Wikipedia contributors. 2026c. *Distance (Graph Theory) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Distance_(graph_theory)>.

Wikipedia contributors. 2026d. *Queue (Abstract Data Type) — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Queue_(abstract_data_type)>.

Back to top
