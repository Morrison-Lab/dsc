# Coloring and Matchings

Code

Graph coloring, the chromatic number, and Hall’s theorem

Published

Last modified: 2027-01-02 00:36:12 (PST)

> **NOTE:**
>
> The definitions of a [coloring](#def-coloring), the [chromatic number](#def-chromatic-number) and a [matching](#def-matching), the bound on the chromatic number by the largest [degree](../chapters/graphs.llms.md#def-degree), and the statement and the structure of the proof of Hall’s theorem follow Sections 15.2 and 15.3 of Koltun [\[1\]](#ref-koltun2008cs103x). The examples and the exercises are new.

# 1 Coloring

> **NOTE:**
>
> **Exercise 1 (Scheduling five exams)** Five courses, A, B, C, D and E, each give a final exam. Two exams can share a time slot only if no student takes both courses. These pairs of courses share a student: A and B, A and C, B and C, C and D, D and E, and E and A. What is the smallest number of time slots that fits all five exams?

> **NOTE:**
>
> *Solution 1*. Draw a vertex for each course and an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) for each pair that shares a student. Two exams joined by an edge need different slots.
>
> A, B and C are joined to each other in pairs, so they need three different slots, and at least 3 slots are needed.
>
> Three slots are enough: put A and D in slot 1, B and E in slot 2, and C in slot 3. Each of the six pairs then has its two courses in different slots, so the smallest number of slots is 3.

> **NOTE:**
>
> **Definition 1 (Coloring)** Let $G = (V, E)$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), and let $k$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer). A $k$-coloring of $G$ [\[1, Sec. 15.2\]](#ref-koltun2008cs103x) is a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $c$ from $V$ to ${\mathopen{}\left\{1, 2, \ldots, k\right\}\mathclose{}}$ that gives the two endpoints of every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) different values, called *colors*. $G$ is $k$-colorable if it has a $k$-coloring.

> **NOTE:**
>
> **Definition 2 (Chromatic number)** The **[chromatic number](https://en.wiktionary.org/wiki/chromatic_number)** $\chi(G)$ of a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$ with no [loops](../chapters/graphs.llms.md#def-graph-loop) [\[1, Sec. 15.2\]](#ref-koltun2008cs103x) is the smallest [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer) $k$ such that $G$ is $k$-colorable.

> **NOTE:**
>
> *Remark 1* (Why the chromatic number needs a graph with no loops). A [loop](../chapters/graphs.llms.md#def-graph-loop) has the same vertex at both ends, so no [coloring](#def-coloring) can give its two ends different colors, and a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with a loop has no $k$-coloring for any $k$. A graph with no loops and $n$ vertices has the $n$-coloring that gives every vertex its own color, so its [chromatic number](#def-chromatic-number) exists and is at most $n$.

> **NOTE:**
>
> **Example 1 (Chromatic numbers of** $K_4$ and $C_5$)  
>
> - In the [complete graph](../chapters/special-graphs.llms.md#def-complete-graph) $K_4$, every two vertices are joined by an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges), so all four vertices need different colors, and its [chromatic number](#def-chromatic-number) is 4.
> - In the [cycle graph](../chapters/special-graphs.llms.md#def-cycle-graph) $C_5$, a [2-coloring](#def-coloring) would alternate colors around the [cycle](../chapters/walks.llms.md#def-graph-cycle) and give the [adjacent vertices](../chapters/graphs.llms.md#def-adjacent) $v_1$ and $v_5$ the same color, so its chromatic number is 3, with the 3-coloring in [Figure 1](#fig-chromatic).
>
> [![Two graphs side by side, with a color number written in each vertex. On the left, K4: four vertices at the corners of a square, every pair joined by a line, colored 1, 2, 3, and 4. On the right, C5: five vertices v1 to v5 around a pentagon, joined in a cycle, colored 1, 2, 1, 2, and 3 in that order. The colors also differ in shade: 1 is white, 2 light yellow, 3 light blue, and 4 dark blue.](../images/graphs-chromatic.svg)](../images/graphs-chromatic.svg "Figure 1: Colorings of K_4 with 4 colors and of C_5 with 3 colors.")
>
> Figure 1: [Colorings](#def-coloring) of $K_4$ with 4 colors and of $C_5$ with 3 colors.

> **NOTE:**
>
> TrevTutor finds the [chromatic number](#def-chromatic-number) of small [graphs](../chapters/graphs.llms.md#def-graph-vertices-edges) and then counts [colorings](#def-coloring) with chromatic polynomials, which go beyond this page, in [Graph Coloring and Chromatic Polynomials](https://www.youtube.com/watch?v=J7g5HMZgKMU) (13 min) [\[2\]](#ref-trevtutorgraphs).

> **NOTE:**
>
> **Theorem 1 (Every graph with no loops and degrees at most** $k$ is $(k + 1)$-colorable) Let $k$ be a [nonnegative integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-nonnegative-integers), and let $G$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with no [loops](../chapters/graphs.llms.md#def-graph-loop) in which every vertex has [degree](../chapters/graphs.llms.md#def-degree) at most $k$. Then $G$ is $(k + 1)$-colorable [\[1, Proposition 15.2.1\]](#ref-koltun2008cs103x), so its [chromatic number](#def-chromatic-number) satisfies
>
> $$\chi(G) \le k + 1.
> \tag{1}$$

> **NOTE:**
>
> *Proof*. The proof is by [induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction) on the number $n$ of vertices of $G$, with $k$ fixed.
>
> If $n = 1$, $G$ has one vertex and, with no [loops](../chapters/graphs.llms.md#def-graph-loop), no [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), so giving that vertex color 1 is a $(k + 1)$-coloring.
>
> Suppose $n \ge 1$, and that every [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with $n$ vertices, no loops, and every [degree](../chapters/graphs.llms.md#def-degree) at most $k$ is $(k + 1)$-colorable. Let $G$ have $n + 1$ vertices, no loops, and every degree at most $k$. Pick a vertex $v$, and let $G'$ be the [subgraph](../chapters/special-graphs.llms.md#def-subgraph) left after removing $v$ and the edges that have $v$ as an endpoint. $G'$ has $n$ vertices and no loops, and removing edges does not raise any degree, so the induction hypothesis gives a $(k + 1)$-coloring $c'$ of $G'$.

> **NOTE:**
>
> *Proof* (continued). Give each vertex other than $v$ its color in $c'$. Since $\deg(v) \le k$, $v$ has at most $k$ [neighbors](../chapters/graphs.llms.md#def-adjacent), which use at most $k$ of the $k + 1$ colors, so some color is used by none of them, and $v$ gets that color. Every edge of $G$ either lies in $G'$, where $c'$ colors its ends differently, or joins $v$ to a neighbor, whose color differs from $v$’s. So this is a $(k + 1)$-coloring of $G$.

> **NOTE:**
>
> **Exercise 2 (Two colors for a square)** Let $G$ be the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) with vertices $a$, $b$, $c$, and $d$, and with [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) ${\mathopen{}\left\{a, b\right\}\mathclose{}}$, ${\mathopen{}\left\{b, c\right\}\mathclose{}}$, ${\mathopen{}\left\{c, d\right\}\mathclose{}}$, and ${\mathopen{}\left\{d, a\right\}\mathclose{}}$.
>
> Show that $G$ is [bipartite](../chapters/special-graphs.llms.md#def-bipartite) by finding a [2-coloring](#def-coloring) of $G$.

> **NOTE:**
>
> *Solution 2*. Give $a$ and $c$ color 1, and give $b$ and $d$ color 2. Each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) joins a vertex of color 1 to a vertex of color 2, so this [coloring](#def-coloring) is a 2-coloring.
>
> Let $V_1 = {\mathopen{}\left\{a, c\right\}\mathclose{}}$ be the vertices of color 1, and $V_2 = {\mathopen{}\left\{b, d\right\}\mathclose{}}$ the vertices of color 2. Then $V_1 \cup V_2 = {\mathopen{}\left\{a, b, c, d\right\}\mathclose{}}$ and $V_1 \cap V_2 = \emptyset$. Each edge has one endpoint in $V_1$ and the other in $V_2$, so $G$ is [bipartite](../chapters/special-graphs.llms.md#def-bipartite).

> **NOTE:**
>
> **Theorem 2 (A graph is bipartite exactly when it is 2-colorable)**  
>
> A [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$ is [bipartite](../chapters/special-graphs.llms.md#def-bipartite) exactly when it is [2-colorable](#def-coloring) [\[1, Sec. 15.3\]](#ref-koltun2008cs103x):
>
> $$\mathopen{}\left(G \text{ is bipartite}\right)\mathclose{} \iff \mathopen{}\left(G \text{ is 2-colorable}\right)\mathclose{}.
> \tag{2}$$
>
> [Figure 2](#fig-bipartite-columns) gives each column of a [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) its own color.
>
> [![Six vertices in two columns. The left column, labeled V1, holds a, b, and c. Each of them is colored 1, in white. The right column, labeled V2, holds w, x, and y. Each of them is colored 2, in light yellow. Lines join a to w, a to x, b to w, b to y, c to x, and c to y. Every line crosses from one column to the other.](../images/graphs-bipartite-columns.svg)](../images/graphs-bipartite-columns.svg "Figure 2: A bipartite graph, with each part given its own color.")
>
> Figure 2: A [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite), with each part given its own color.

> **NOTE:**
>
> *Proof*. Let $G = (V, E)$. Suppose first that $G$ is [bipartite](../chapters/special-graphs.llms.md#def-bipartite), with $V_1$ and $V_2$ as in that definition. Give the vertices of $V_1$ color 1 and those of $V_2$ color 2. Every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) has one endpoint in $V_1$ and the other in $V_2$, so its endpoints get different colors, and this is a 2-coloring.
>
> Suppose instead that $c$ is a 2-coloring of $G$. Let $V_1$ be the set of vertices with color 1, and $V_2$ the set with color 2. Every vertex has exactly one color, so $V_1 \cup V_2 = V$ and $V_1 \cap V_2 = \emptyset$. The two endpoints of every edge have different colors, so one is in $V_1$ and the other in $V_2$, and $G$ is bipartite.

# 2 Matchings

> **NOTE:**
>
> **Exercise 3 (Assigning projects)** Four students each list the projects they are willing to work on:
>
> - Ana: projects 1 and 2;
> - Ben: project 1;
> - Cal: projects 2 and 3;
> - Dee: projects 3 and 4.
>
> Give each student a different project from their own list.

> **NOTE:**
>
> *Solution 3*. Ben lists only project 1, so Ben gets project 1. Then Ana must get project 2, the other project on her list. Cal can then take only project 3, and Dee only project 4.
>
> So Ana gets 2, Ben gets 1, Cal gets 3, and Dee gets 4, and each student has a different project from their list.

> **NOTE:**
>
> **Definition 3 (Matching)**  
>
> Let $G = (V, E)$ be a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges). A **matching** in $G$ is a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) $M \subseteq E$ of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), none of them a [loop](../chapters/graphs.llms.md#def-graph-loop), such that no two edges of $M$ share an [endpoint](../chapters/graphs.llms.md#def-graph-vertices-edges) [\[1, Definition 15.3.3\]](#ref-koltun2008cs103x), [\[3\]](#ref-wiktionary_matching).

> **NOTE:**
>
> **Definition 4 (Vertices a matching covers)** Let $M$ be a [matching](#def-matching) in a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$. $M$ **[covers](https://en.wiktionary.org/wiki/covers)** a vertex $v$ of $G$ if $v$ is an endpoint of an edge of $M$.

> **NOTE:**
>
> **Definition 5 (Perfect matching)** A [matching](#def-matching) $M$ in a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $G$ is a **[perfect matching](https://en.wikipedia.org/wiki/Perfect_matching)** [\[1, Sec. 15.3\]](#ref-koltun2008cs103x) if it [covers](#def-matching-cover) every vertex of $G$.

> **NOTE:**
>
> **Example 2 (The project assignment as a matching)**  
>
> In [Exercise 3](#exr-project-assignment), join each student by an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) to each project on their list. The [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) is [bipartite](../chapters/special-graphs.llms.md#def-bipartite), with the students on one side and the projects on the other. The assignment in [Solution 3](#sol-project-assignment) is the set of thick edges in [Figure 3](#fig-project-matching). No two of them share an endpoint, so it is a [matching](#def-matching), and it [covers](#def-matching-cover) all eight vertices, so it is a [perfect matching](#def-perfect-matching).
>
> [![Students Ana, Ben, Cal, and Dee in a left column, and projects 1 to 4 in a right column. Thick solid lines join Ana to 2, Ben to 1, Cal to 3, and Dee to 4. Thin dashed lines join Ana to 1, Cal to 2, and Dee to 3, the edges outside the matching.](../images/graphs-project-matching.svg)](../images/graphs-project-matching.svg "Figure 3: The project graph, with the matching drawn thick.")
>
> Figure 3: The project [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with the [matching](#def-matching) drawn thick.

> **NOTE:**
>
> **Definition 6 (Hall’s condition)**  
>
> Let $G$ be a [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite), and denote its sides $V_1$ and $V_2$ by $X$ and $Y$. For a set $S \subseteq X$, let $N(S)$ be the set of vertices [adjacent](../chapters/graphs.llms.md#def-adjacent) to at least one vertex of $S$, called the *neighbors* of $S$. $G$ meets **Hall’s condition** [\[1, Sec. 15.3\]](#ref-koltun2008cs103x) if every subset of $X$ has at least as many neighbors as members:
>
> $${\mathopen{}\left|N(S)\right|\mathclose{}} \ge {\mathopen{}\left|S\right|\mathclose{}} \text{ for every } S \subseteq X.
> \tag{3}$$

> **NOTE:**
>
> **Example 3 (Checking Hall’s condition for the project assignment)**  
>
> Take the [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) of [Example 2](#exm-matching), with the students as $X$ and the projects as $Y$. For the set $S$ of Ana, Ben, and Cal, shaded in [Figure 4](#fig-project-hall), the [neighbors](#def-hall-condition) are $N(S) = {\mathopen{}\left\{1, 2, 3\right\}\mathclose{}}$, so ${\mathopen{}\left|N(S)\right|\mathclose{}} = 3 = {\mathopen{}\left|S\right|\mathclose{}}$. Checking every subset of $X$ the same way gives no set $S$ with ${\mathopen{}\left|N(S)\right|\mathclose{}} < {\mathopen{}\left|S\right|\mathclose{}}$, so the [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) meets [Hall’s condition](#def-hall-condition).
>
> [![Students Ana, Ben, Cal, and Dee in a left column, and projects 1 to 4 in a right column, with a line from each student to each project on their list. Ana is joined to projects 1 and 2. Ben is joined to project 1. Cal is joined to projects 2 and 3. Dee is joined to projects 3 and 4. Ana, Ben, and Cal are shaded gray, and so are projects 1, 2, and 3, the projects they are joined to.](../images/graphs-project-hall.svg)](../images/graphs-project-hall.svg "Figure 4: The project graph, with S and N(S) shaded.")
>
> Figure 4: The project [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with $S$ and $N(S)$ shaded.

> **NOTE:**
>
> **Theorem 3 (Hall’s theorem: a matching can cover one side exactly when every set of its vertices has enough neighbors)** Let $G$ be a [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) with sides $X$ and $Y$ and neighbor sets $N(S)$, as in [Definition 6](#def-hall-condition). Then $G$ has a [matching](#def-matching) that [covers](#def-matching-cover) every vertex of $X$ exactly when $G$ meets [Hall’s condition](#def-hall-condition):
>
> $$\mathopen{}\left(\text{some matching covers } X\right)\mathclose{}
> \iff
> \mathopen{}\left(\forall S \subseteq X : {\mathopen{}\left|N(S)\right|\mathclose{}} \ge {\mathopen{}\left|S\right|\mathclose{}}\right)\mathclose{}.
> \tag{4}$$
>
> The source proves the version for [perfect matchings](#def-perfect-matching) [\[1, Theorem 15.3.4\]](#ref-koltun2008cs103x).

> **NOTE:**
>
> *Proof*. Suppose first that a [matching](#def-matching) $M$ [covers](#def-matching-cover) $X$, and let $S \subseteq X$. Each vertex of $S$ is an endpoint of an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) of $M$, whose other endpoint is a neighbor in $Y$. No two edges of $M$ share an endpoint, so these [neighbors](../chapters/graphs.llms.md#def-adjacent) are all different, and $N(S)$ has at least ${\mathopen{}\left|S\right|\mathclose{}}$ members.

> **NOTE:**
>
> *Proof* (continued). For the other direction, the proof is by [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) on $m = {\mathopen{}\left|X\right|\mathclose{}}$: every [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) whose side $X$ has $m$ vertices and that meets [Hall’s condition](#def-hall-condition) has a [matching](#def-matching) that [covers](#def-matching-cover) $X$. If $m = 0$, the empty matching covers $X$. Suppose $m \ge 1$, that the claim holds for every smaller ${\mathopen{}\left|X\right|\mathclose{}}$, and that $G$ meets Hall’s condition. There are two cases.

> **NOTE:**
>
> *Proof* (continued). *Case 1: every nonempty* $S \subsetneq X$ has ${\mathopen{}\left|N(S)\right|\mathclose{}} \ge {\mathopen{}\left|S\right|\mathclose{}} + 1$. Pick $x \in X$. Hall’s condition for ${\mathopen{}\left\{x\right\}\mathclose{}}$ gives a neighbor $y$ of $x$. If $x$ and $y$ are the only [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) of $G$, the [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) from $x$ to $y$ alone is a [matching](#def-matching) that [covers](#def-matching-cover) $X$. Suppose that $G$ has other vertices. Let $G'$ be the [subgraph](../chapters/special-graphs.llms.md#def-subgraph) left after removing $x$ and $y$ and the edges at them.

> **NOTE:**
>
> *Proof* (continued).
>
> *Case 1, continued.* For a nonempty $S \subseteq X \setminus {\mathopen{}\left\{x\right\}\mathclose{}}$, $S$ is a nonempty proper subset of $X$, and every neighbor of $S$ in $G$ other than $y$ is still a neighbor in $G'$, so $S$ has at least $\mathopen{}\left({\mathopen{}\left|S\right|\mathclose{}} + 1\right)\mathclose{} - 1 = {\mathopen{}\left|S\right|\mathclose{}}$ neighbors in $G'$. So $G'$ meets Hall’s condition with $m - 1$ vertices on its $X$ side, and the induction hypothesis gives a matching $M'$ of $G'$ that covers $X \setminus {\mathopen{}\left\{x\right\}\mathclose{}}$. No edge of $M'$ has $x$ or $y$ as an endpoint, so $M'$ with the edge from $x$ to $y$ added is a matching of $G$ that covers $X$.

> **NOTE:**
>
> *Proof* (continued). *Case 2: some nonempty* $S_0 \subsetneq X$ has ${\mathopen{}\left|N(S_0)\right|\mathclose{}} = {\mathopen{}\left|S_0\right|\mathclose{}}$. Let $G_1$ be the subgraph on the vertices $S_0 \cup N(S_0)$ with the edges of $G$ between them, and let $G_2$ be the subgraph on the other vertices, $\mathopen{}\left(X \setminus S_0\right)\mathclose{} \cup \mathopen{}\left(Y \setminus N(S_0)\right)\mathclose{}$, with the edges of $G$ between them.
>
> Every neighbor of a set $S \subseteq S_0$ lies in $N(S_0)$, so $S$ has the same neighbors in $G_1$ as in $G$, and $G_1$ meets Hall’s condition. Since ${\mathopen{}\left|S_0\right|\mathclose{}} < m$, the induction hypothesis gives a matching $M_1$ of $G_1$ that covers $S_0$.

> **NOTE:**
>
> *Proof* (continued).
>
> *Case 2, continued.* Let $S \subseteq X \setminus S_0$, and let $T$ be its set of neighbors in $G_2$. Every neighbor of $S \cup S_0$ in $G$ is in $N(S_0)$ or in $T$, so Hall’s condition for $S \cup S_0$ gives
>
> $$\begin{aligned}
> {\mathopen{}\left|S\right|\mathclose{}} + {\mathopen{}\left|S_0\right|\mathclose{}}
> &= {\mathopen{}\left|S \cup S_0\right|\mathclose{}}
> && \text{(disjoint sets)}
> \\&\le {\mathopen{}\left|N(S \cup S_0)\right|\mathclose{}}
> && \text{(Hall's condition)}
> \\&\le {\mathopen{}\left|T\right|\mathclose{}} + {\mathopen{}\left|N(S_0)\right|\mathclose{}}
> && \text{(in } T \text{ or } N(S_0) \text{)}
> \\&= {\mathopen{}\left|T\right|\mathclose{}} + {\mathopen{}\left|S_0\right|\mathclose{}}.
> && \text{(choice of } S_0 \text{)}
> \end{aligned}
> \tag{5}$$

> **NOTE:**
>
> *Proof* (continued).
>
> *Case 2, continued.* By [Equation 5](#eq-hall-case-two), ${\mathopen{}\left|T\right|\mathclose{}} \ge {\mathopen{}\left|S\right|\mathclose{}}$, so $G_2$ meets [Hall’s condition](#def-hall-condition). Since $S_0$ is nonempty, ${\mathopen{}\left|X \setminus S_0\right|\mathclose{}} < m$, and the induction hypothesis gives a matching $M_2$ of $G_2$ that covers $X \setminus S_0$.
>
> $G_1$ and $G_2$ share no vertex, so no edge of $M_1$ shares an endpoint with an edge of $M_2$, and $M_1 \cup M_2$ is a matching of $G$ that covers $S_0 \cup \mathopen{}\left(X \setminus S_0\right)\mathclose{} = X$.

> **NOTE:**
>
> **Corollary 1 (A bipartite graph with equal sides that meets Hall’s condition has a perfect matching)** Let $G$ be a [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) with sides $X$ and $Y$, as in [Definition 6](#def-hall-condition), and ${\mathopen{}\left|X\right|\mathclose{}} = {\mathopen{}\left|Y\right|\mathclose{}}$. Then $G$ has a [perfect matching](#def-perfect-matching) exactly when $G$ meets [Hall’s condition](#def-hall-condition).

> **NOTE:**
>
> *Proof*. Every [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) of a [bipartite graph](../chapters/special-graphs.llms.md#def-bipartite) has one endpoint in $X$ and one in $Y$, so a [matching](#def-matching) with $j$ edges [covers](#def-matching-cover) exactly $j$ vertices of $X$ and $j$ of $Y$. A matching that covers $X$ therefore has ${\mathopen{}\left|X\right|\mathclose{}} = {\mathopen{}\left|Y\right|\mathclose{}}$ edges, and it covers $Y$ too, so it is perfect. Conversely, a [perfect matching](#def-perfect-matching) covers $X$. [Theorem 3](#thm-hall) then gives the claim.

> **NOTE:**
>
> **Example 4 (When no assignment exists)**  
>
> In [Exercise 3](#exr-project-assignment), Ben lists only project 1. Change Ana’s list to project 1 alone as well. Then the set $S$ of Ana and Ben, shaded in [Figure 5](#fig-project-hall-fails), has [neighbors](#def-hall-condition) $N(S) = {\mathopen{}\left\{1\right\}\mathclose{}}$, so ${\mathopen{}\left|N(S)\right|\mathclose{}} = 1 < 2 = {\mathopen{}\left|S\right|\mathclose{}}$. By [Hall’s theorem](#thm-hall), no [matching](#def-matching) [covers](#def-matching-cover) all four students, so no assignment gives every student a different project from their list.
>
> [![Students Ana, Ben, Cal, and Dee in a left column, and projects 1 to 4 in a right column, with a line from each student to each project on the changed lists. Ana and Ben are each joined to project 1. Cal is joined to projects 2 and 3. Dee is joined to projects 3 and 4. Ana and Ben are shaded gray, and so is project 1, the only project either is joined to.](../images/graphs-project-hall-fails.svg)](../images/graphs-project-hall-fails.svg "Figure 5: The changed graph, with S and N(S) shaded.")
>
> Figure 5: The changed [graph](../chapters/graphs.llms.md#def-graph-vertices-edges), with $S$ and $N(S)$ shaded.

# Definitions on this page

- [Definition 1 (Coloring)](#def-coloring)
- [Definition 2 (Chromatic number)](#def-chromatic-number)
- [Definition 3 (Matching)](#def-matching)
- [Definition 4 (Vertices a matching covers)](#def-matching-cover)
- [Definition 5 (Perfect matching)](#def-perfect-matching)
- [Definition 6 (Hall’s condition)](#def-hall-condition)

# References

\[1\]

V. Koltun, “Discrete structures lecture notes.” Stanford University, CS 103X, 2008. Available: <https://web.stanford.edu/class/cs103x/cs103x-notes.pdf>

\[2\]

TrevTutor, “Discrete math (counting, recurrence relations, generating functions, probability, graph theory).” YouTube playlist. Available: <https://www.youtube.com/playlist?list=PLDDGPdw7e6Aj0amDsYInT_8p6xTSTGEi2>

\[3\]

Wiktionary contributors, “Matching — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/matching>

Back to top
