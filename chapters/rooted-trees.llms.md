# Rooted Trees

Code

Roots, parents and children, leaves, subtrees, levels and height, counting edges, and full m-ary trees

Published

Last modified: 2026-12-31 14:34:21 (PST)

> **NOTE:**
>
> These come from Kameron Decker Harris’s Fall 2026 lecture notes on trees:
>
> - rooted trees, with the root, parents, children, ancestors, descendants, leaves, internal vertices and subtrees, and the fact that choosing a different root gives a different rooted tree;
> - the idea of [splitting a rooted tree into smaller ones](#thm-root-and-subtrees), and the second proof about the number of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), which uses it;
> - the level of a vertex and the height of a rooted tree;
> - the theorem that a tree with $n$ vertices has $n - 1$ edges;
> - $m$-ary and [full](#def-full-m-ary-tree) $m$-ary trees, and the counts of vertices and leaves of a full $m$-ary tree from its internal vertices;
> - the [bound on the number of leaves from the height](#thm-leaf-bound), with its proof.
>
> Siblings are left out. The first proof that a tree with $n$ vertices has $n - 1$ edges, the other proofs, the examples, and the exercises are new.

# 1 Rooted trees

## 1.1 Roots, parents, and children

> **NOTE:**
>
> **Exercise 1 (Passing the news)** Eight members of a club, $a$ to $h$, pass news by phone. Member $a$ hears it first. [Figure 1](#fig-phone) draws the calls, with each caller above the members it calls.
>
> [![Eight labeled points in four rows, marked level 0 to level 3 on the right. Level 0 holds a. Level 1 holds b, c, and d, each joined to a. Level 2 holds e and f, each joined to b, and g, joined to d. Level 3 holds h, joined to g.](../images/trees-phone.svg)](../images/trees-phone.svg "Figure 1: The calls that pass the news from a to the other seven members.")
>
> Figure 1: The calls that pass the news from $a$ to the other seven members.
>
> How many calls does the news pass through from $a$ to $h$, counting the call to $h$?

> **NOTE:**
>
> *Solution 1*. Three. Member $h$ hears the news only from $g$, $g$ only from $d$, and $d$ only from $a$, so the news goes $a, d, g, h$, through the three calls from $a$ to $d$, from $d$ to $g$ and from $g$ to $h$.

> **NOTE:**
>
> **Definition 1 (Rooted tree)** A **[rooted tree](https://en.wiktionary.org/wiki/rooted_tree)** [\[1\]](#ref-wikipedia_tree_graph_theory) is a tree ([Definition: Tree](../chapters/trees.llms.md#def-tree)) $T$ together with one of its vertices $r$, called the *root* of $T$.

> **NOTE:**
>
> **Example 1 (The phone tree)** The calls of [Exercise 1](#exr-phone-calls) form a [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $C$, with the eight members as [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and an [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) for each call:
>
> $${\mathopen{}\left\{a, b\right\}\mathclose{}}, {\mathopen{}\left\{a, c\right\}\mathclose{}}, {\mathopen{}\left\{a, d\right\}\mathclose{}}, {\mathopen{}\left\{b, e\right\}\mathclose{}}, {\mathopen{}\left\{b, f\right\}\mathclose{}}, {\mathopen{}\left\{d, g\right\}\mathclose{}}, {\mathopen{}\left\{g, h\right\}\mathclose{}}.
> \tag{1}$$
>
> $C$ is a [tree](../chapters/trees.llms.md#def-tree). With $a$ as its root, $C$ is a [rooted tree](#def-rooted-tree), the *phone tree*. [Figure 1](#fig-phone) draws it with the root at the top.

> **NOTE:**
>
> **Example 2 (Checking that the calls form a tree)** The [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $C$ of [Figure 1](#fig-phone) is a [tree](../chapters/trees.llms.md#def-tree) for two reasons.
>
> - $C$ is [connected](../chapters/walks.llms.md#def-connected). The news reaches every member from $a$ along calls, and two of those [walks](../chapters/walks.llms.md#def-walk), one read backward, lead from any member to any other.
> - $C$ has no [cycles](../chapters/walks.llms.md#def-graph-cycle), by [Lemma: A vertex of degree 1 is on no cycle](../chapters/trees.llms.md#lem-degree-one). Take out $c$, $e$, $f$, and $h$, which have [degree](../chapters/graphs.llms.md#def-degree) 1. Then take out $b$ and $g$, and then $a$. Only $d$ is left, with no [edges](../chapters/graphs.llms.md#def-graph-vertices-edges).

> **NOTE:**
>
> **Definition 2 (Parent)** Let $T$ be a rooted tree ([Definition 1](#def-rooted-tree)) with root $r$, and let $v \ne r$ be a vertex of $T$. By [Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths), there is exactly one path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) $r = v_0, v_1, \ldots, v_k = v$ from $r$ to $v$, and $k \ge 1$ since $v \ne r$. The **[parent](https://en.wiktionary.org/wiki/parent)** of $v$ [\[1\]](#ref-wikipedia_tree_graph_theory) is the vertex $v_{k - 1}$ just before $v$ on this path. The root has no parent.

> **NOTE:**
>
> **Example 3 (Parents in the phone tree)** In the phone tree ([Example 1](#exm-phone-tree)), the path from $a$ to $h$ is $a, d, g, h$, so the parent ([Definition 2](#def-tree-parent)) of $h$ is $g$. The path from $a$ to $b$ is $a, b$, so the parent of $b$ is $a$. The parent of each member other than $a$ is the member who called them.

> **NOTE:**
>
> **Definition 3 (Child)** A vertex $v$ of a rooted tree ([Definition 1](#def-rooted-tree)) is a **[child](https://en.wiktionary.org/wiki/child)** of a vertex $u$ [\[1\]](#ref-wikipedia_tree_graph_theory) if $u$ is the parent ([Definition 2](#def-tree-parent)) of $v$.

> **NOTE:**
>
> **Example 4 (Children in the phone tree)** In the phone tree ([Example 1](#exm-phone-tree)),
>
> - the children ([Definition 3](#def-tree-child)) of $a$ are $b$, $c$ and $d$;
> - the children of $b$ are $e$ and $f$;
> - the only child of $d$ is $g$, and the only child of $g$ is $h$;
> - $c$, $e$, $f$ and $h$ have no children.
>
> These are the members each member calls.

> **NOTE:**
>
> **Lemma 1 (Every edge joins a vertex to its parent)** Let $T$ be a rooted tree ([Definition 1](#def-rooted-tree)). For every edge ${\mathopen{}\left\{u, w\right\}\mathclose{}}$ of $T$, one of $u$ and $w$ is the parent ([Definition 2](#def-tree-parent)) of the other.

> **NOTE:**
>
> *Proof*. Let $r$ be the root, and let $r = p_0, p_1, \ldots, p_m = u$ be the path from $r$ to $u$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)). Also $w \ne u$, since a tree has no loops ([Remark: A tree is a simple graph](../chapters/trees.llms.md#rem-tree-simple)).
>
> - If $w$ is not on this path, then $p_0, \ldots, p_m, w$ is a path from $r$ to $w$, since its vertices are all different and ${\mathopen{}\left\{u, w\right\}\mathclose{}}$ is an edge. By [Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths) it is the path from $r$ to $w$, so $u$ is the parent of $w$.
> - If $w$ is on this path, then $w = p_i$ for some $i < m$. If $i = m - 1$, then $w$ is the parent of $u$. Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that $i \le m - 2$. Then $p_i, p_{i + 1}, \ldots, p_m, p_i$, whose last step uses the edge ${\mathopen{}\left\{u, w\right\}\mathclose{}}$, is a closed walk of length $m - i + 1 \ge 3$ whose vertices before the last one are all different. As in the proof of [Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths), its edges are all different, so it is a cycle ([Definition: Cycle](../chapters/walks.llms.md#def-graph-cycle)), which a tree does not have.

## 1.2 Ancestors, descendants, and leaves

> **NOTE:**
>
> **Definition 4 (Ancestor)** Let $T$ be a rooted tree ([Definition 1](#def-rooted-tree)) with root $r$, and let $v$ be a vertex of $T$. A vertex $u \ne v$ is an **[ancestor](https://en.wiktionary.org/wiki/ancestor)** of $v$ [\[1\]](#ref-wikipedia_tree_graph_theory) if $u$ is on the path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) from $r$ to $v$.

> **NOTE:**
>
> **Example 5 (Ancestors in the phone tree)**  
>
> In the phone tree ([Example 1](#exm-phone-tree)), the path from $a$ to $h$ is $a, d, g, h$, so the ancestors ([Definition 4](#def-ancestor)) of $h$ are $a$, $d$ and $g$. The root $a$ is an ancestor of every other vertex, and has no ancestors itself. The parent of a vertex is always one of its ancestors.
>
> [Figure 2](#fig-phone-ancestors) shades the ancestors of $h$.
>
> [![The phone tree: a at the top, joined to b, c and d below it, with e and f below b, g below d, and h below g. The points a, d and g are shaded, and h has a second ring around it.](../images/trees-phone-ancestors.svg)](../images/trees-phone-ancestors.svg "Figure 2: The ancestors of h in the phone tree, shaded. The vertex h has a double ring.")
>
> Figure 2: The [ancestors](#def-ancestor) of $h$ in the phone [tree](../chapters/trees.llms.md#def-tree), shaded. The [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $h$ has a double ring.

> **NOTE:**
>
> **Definition 5 (Descendant)** A vertex $v$ of a rooted tree ([Definition 1](#def-rooted-tree)) is a **[descendant](https://en.wiktionary.org/wiki/descendant)** of a vertex $u$ [\[1\]](#ref-wikipedia_tree_graph_theory) if $u$ is an ancestor ([Definition 4](#def-ancestor)) of $v$.

> **NOTE:**
>
> **Example 6 (Descendants in the phone tree)**  
>
> In the phone tree ([Example 1](#exm-phone-tree)),
>
> - the [descendants](#def-descendant) of $d$, shaded in [Figure 3](#fig-phone-descendants), are $g$ and $h$, the members who hear the news through $d$;
> - the descendants of $a$ are the seven other members;
> - $c$ has no descendants.
>
> [![The phone tree: a at the top, joined to b, c and d below it, with e and f below b, g below d, and h below g. The points g and h are shaded, and d has a second ring around it.](../images/trees-phone-descendants.svg)](../images/trees-phone-descendants.svg "Figure 3: The descendants of d in the phone tree, shaded. The vertex d has a double ring.")
>
> Figure 3: The [descendants](#def-descendant) of $d$ in the phone [tree](../chapters/trees.llms.md#def-tree), shaded. The [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $d$ has a double ring.

> **NOTE:**
>
> **Definition 6 (Leaf)** A **[leaf](https://en.wiktionary.org/wiki/leaf)** of a rooted tree ([Definition 1](#def-rooted-tree)) [\[1\]](#ref-wikipedia_tree_graph_theory) is a vertex with no children ([Definition 3](#def-tree-child)).

> **NOTE:**
>
> **Example 7 (Leaves of the phone tree)**  
>
> The leaves ([Definition 6](#def-tree-leaf)) of the phone tree ([Example 1](#exm-phone-tree)) are $c$, $e$, $f$ and $h$, the members who call no one. In a rooted tree with only one vertex, the root is a leaf.
>
> [Figure 4](#fig-phone-leaves) shades the leaves of the phone tree.
>
> [![The phone tree: a at the top, joined to b, c and d below it, with e and f below b, g below d, and h below g. The points c, e, f and h, which have no points below them, are shaded.](../images/trees-phone-leaves.svg)](../images/trees-phone-leaves.svg "Figure 4: The leaves of the phone tree, shaded.")
>
> Figure 4: The [leaves](#def-tree-leaf) of the phone [tree](../chapters/trees.llms.md#def-tree), shaded.

> **NOTE:**
>
> **Definition 7 (Internal vertex)** An **[internal](https://en.wiktionary.org/wiki/internal) [vertex](https://en.wiktionary.org/wiki/vertex)** of a rooted tree ([Definition 1](#def-rooted-tree)) [\[1\]](#ref-wikipedia_tree_graph_theory) is a vertex with at least one child ([Definition 3](#def-tree-child)).

> **NOTE:**
>
> **Example 8 (Internal vertices of the phone tree)**  
>
> The internal vertices ([Definition 7](#def-internal-vertex)) of the phone tree ([Example 1](#exm-phone-tree)) are $a$, $b$, $d$ and $g$, the members who call someone. Each vertex of a rooted tree is either a leaf ([Definition 6](#def-tree-leaf)) or an internal vertex, and not both.
>
> [Figure 5](#fig-phone-internal) shades the internal vertices.
>
> [![The phone tree: a at the top, joined to b, c and d below it, with e and f below b, g below d, and h below g. The points a, b, d and g, which each have at least one point below them, are shaded.](../images/trees-phone-internal.svg)](../images/trees-phone-internal.svg "Figure 5: The internal vertices of the phone tree, shaded. The vertices that are not shaded are its leaves.")
>
> Figure 5: The [internal vertices](#def-internal-vertex) of the phone [tree](../chapters/trees.llms.md#def-tree), shaded. The [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) that are not shaded are its [leaves](#def-tree-leaf).

## 1.3 Subtrees, levels, and height

> **NOTE:**
>
> **Definition 8 (Subtree)** Let $T$ be a rooted tree ([Definition 1](#def-rooted-tree)), and let $v$ be a vertex of $T$. The **[subtree](https://en.wiktionary.org/wiki/subtree)** of $T$ rooted at $v$ [\[1\]](#ref-wikipedia_tree_graph_theory) is the subgraph ([Definition: Subgraph](../chapters/special-graphs.llms.md#def-subgraph)) of $T$ whose vertices are $v$ and its descendants ([Definition 5](#def-descendant)), and whose edges are the edges of $T$ with both endpoints among those vertices, with $v$ as its root.

> **NOTE:**
>
> **Example 9 (A subtree of the phone tree)** In the phone tree ([Example 1](#exm-phone-tree)), the subtree ([Definition 8](#def-subtree)) rooted at $d$ has the vertices $d$, $g$ and $h$ and the edges ${\mathopen{}\left\{d, g\right\}\mathclose{}}$ and ${\mathopen{}\left\{g, h\right\}\mathclose{}}$. It is the part of [Figure 1](#fig-phone) below $d$, together with $d$. The subtree rooted at a leaf, such as $c$, has one vertex and no edges, and the subtree rooted at $a$ is the whole phone tree.

> **NOTE:**
>
> *Remark 1* (A subtree is a tree). The subtree ([Definition 8](#def-subtree)) of a rooted tree $T$ rooted at $v$ is a tree ([Definition: Tree](../chapters/trees.llms.md#def-tree)), so it is a rooted tree. It has no cycles, since a cycle in it would be a cycle in $T$. It is connected: let $d$ be a descendant ([Definition 5](#def-descendant)) of $v$, and let $r = x_0, x_1, \ldots, x_k = d$ be the path from the root $r$ of $T$ to $d$, which goes through $v = x_i$. For each $j > i$, the path $x_0, \ldots, x_j$ goes from $r$ to $x_j$ and passes through $v$, so it is the path from $r$ to $x_j$ ([Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths)), and $x_j$ is a descendant of $v$. So $x_i, \ldots, x_k$ is a walk from $v$ to $d$ in the subtree.

> **NOTE:**
>
> **Definition 9 (Level)** The **[level](https://en.wiktionary.org/wiki/level)** $\operatorname{level}(v)$ of a vertex $v$ of a rooted tree ([Definition 1](#def-rooted-tree)) with root $r$ [\[1\]](#ref-wikipedia_tree_graph_theory) is the length of the path ([Definition: Path](../chapters/walks.llms.md#def-graph-path)) from $r$ to $v$.

> **NOTE:**
>
> **Example 10 (Levels in the phone tree)** In the phone tree ([Example 1](#exm-phone-tree)), as [Figure 1](#fig-phone) marks,
>
> - the root $a$ is at level ([Definition 9](#def-tree-level)) 0;
> - $b$, $c$ and $d$ are at level 1;
> - $e$, $f$ and $g$ are at level 2;
> - $h$ is at level 3.
>
> The level of a member is the number of calls the news passes through to reach that member, which [Solution 1](#sol-phone-calls) found for $h$.

> **NOTE:**
>
> **Lemma 2 (A child is one level below its parent)** Let $v$ be a vertex of a rooted tree ([Definition 1](#def-rooted-tree)) other than the root $r$, and let $u$ be its parent ([Definition 2](#def-tree-parent)). Then the path from $r$ to $v$ is the path from $r$ to $u$ followed by $v$, and
>
> $$\operatorname{level}(v) = \operatorname{level}(u) + 1.$$

> **NOTE:**
>
> *Proof*. Let $r = v_0, v_1, \ldots, v_k = v$ be the path from $r$ to $v$, so that $u = v_{k - 1}$. The vertices $v_0, \ldots, v_{k - 1}$ are all different, so $v_0, \ldots, v_{k - 1}$ is a path from $r$ to $u$, and by [Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths) it is the path from $r$ to $u$. Its length is $k - 1$, so $\operatorname{level}(u) = k - 1 = \operatorname{level}(v) - 1$ ([Definition 9](#def-tree-level)).

> **NOTE:**
>
> **Definition 10 (Height)** The **[height](https://en.wiktionary.org/wiki/height)** of a rooted tree ([Definition 1](#def-rooted-tree)) [\[1\]](#ref-wikipedia_tree_graph_theory) is the largest level ([Definition 9](#def-tree-level)) of its vertices. We denote the height of a rooted tree $T$ by ${h\mathopen{}\left(T\right)\mathclose{}}$.

> **NOTE:**
>
> Luvreet Sangha defines the height of an extended binary tree by recursion in [5.3.3 Height of Extended Binary Rooted Trees](https://www.youtube.com/watch?v=o07RYr9BYLA) (14 min) [\[2\]](#ref-sangha2024discrete).

> **NOTE:**
>
> **Example 11 (The height of the phone tree)** The phone tree ([Example 1](#exm-phone-tree)) has height ([Definition 10](#def-tree-height)) 3, since its deepest vertex, $h$, is at level 3 ([Example 10](#exm-tree-level)). The news reaches every member within three calls.

> **NOTE:**
>
> **Example 12 (Another root)** Suppose that $c$ hears the news first, and that it travels along the same seven [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) of the [tree](../chapters/trees.llms.md#def-tree) $C$ of [Example 1](#exm-phone-tree). Then $C$ with root $c$ is a different [rooted tree](#def-rooted-tree), drawn in [Figure 6](#fig-phone-c).
>
> [![The same eight points and seven edges as the phone tree, drawn with c at the top, marked level 0 to level 4 on the right. Level 0 holds c. Level 1 holds a, joined to c. Level 2 holds b and d, each joined to a. Level 3 holds e and f, each joined to b, and g, joined to d. Level 4 holds h, joined to g.](../images/trees-phone-c.svg)](../images/trees-phone-c.svg "Figure 6: The tree C with root c.")
>
> Figure 6: The tree $C$ with root $c$.

> **NOTE:**
>
> **Example 13 (The phone tree with a new root)** The [tree](../chapters/trees.llms.md#def-tree) $C$ of [Example 1](#exm-phone-tree) has root $a$ in [Figure 1](#fig-phone) and root $c$ in [Figure 6](#fig-phone-c). With root $c$, the parts of $C$ change.
>
> - The [parent](#def-tree-parent) of $a$ is now $c$. The [children](#def-tree-child) of $a$ are $b$ and $d$.
> - The [path](../chapters/walks.llms.md#def-graph-path) from $c$ to $h$ is $c, a, d, g, h$, so $h$ is at [level](#def-tree-level) 4. The [height](#def-tree-height) of $C$ is 4.
> - The [leaves](#def-tree-leaf) are $e$, $f$, and $h$, and $c$ is now an [internal vertex](#def-internal-vertex).

# 2 Counting edges

> **NOTE:**
>
> **Exercise 2 (Counting the calls)** A club with 40 members passes news by phone. One member hears it first, and every other member hears it in exactly one call, from a member who already knows it. How many calls are made in all?

> **NOTE:**
>
> *Solution 2*. There are 39 calls. Each call goes to exactly one member who did not know the news, and each of the 39 members other than the first gets exactly one call. So there is one call for each of those 39 members.

> **NOTE:**
>
> **Theorem 1 (A tree with** $n$ vertices has $n - 1$ edges) Every tree $T = (V, E)$ ([Definition: Tree](../chapters/trees.llms.md#def-tree)) with $n$ vertices has $n - 1$ edges.

> **NOTE:**
>
> *Proof*. Choose any vertex $r$ of $T$ as a root ([Definition 1](#def-rooted-tree)). For each vertex $v \ne r$, let $e(v)$ be the edge joining $v$ to its parent ([Definition 2](#def-tree-parent)) $u$, which is an edge since $u$ and $v$ are consecutive vertices of a path.
>
> **Every edge is** $e(v)$ for some $v$. By [Lemma 1](#lem-parent-edge), one endpoint of each edge is the parent of the other endpoint $v$, and then the edge is $e(v)$.
>
> **Different vertices give different edges.** Suppose, for contradiction ([Definition 3 in Contrapositive and Contradiction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/contrapositive-contradiction.html#def-proof-by-contradiction)), that $e(v) = e(w)$ for two vertices $v \ne w$. The endpoints of this edge are $v$ and its parent, and also $w$ and its parent, so $w$ is the parent of $v$ and $v$ is the parent of $w$. By [Lemma 2](#lem-level-parent),
>
> $$\operatorname{level}(v) = \operatorname{level}(w) + 1 = \operatorname{level}(v) + 2,$$
>
> which is false.
>
> So, listing the $n - 1$ vertices other than $r$ as $v_1, \ldots, v_{n - 1}$, the list $e(v_1), \ldots, e(v_{n - 1})$ has each edge of $T$ exactly once, and ${\mathopen{}\left|E\right|\mathclose{}} = n - 1$ ([Definition 2 in Cardinality (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-cardinality)).

> **NOTE:**
>
> **Example 14 (Counting edges)** [Theorem 1](#thm-tree-edges) gives the number of [edges](../chapters/graphs.llms.md#def-graph-vertices-edges) in each [tree](../chapters/trees.llms.md#def-tree).
>
> - The pipes tree of [Example: The pipes form a tree](../chapters/trees.llms.md#exm-pipes-tree) has 7 [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and 6 edges.
> - The phone tree of [Figure 1](#fig-phone) has 8 vertices and 7 edges.
> - Each [connected component](../chapters/walks.llms.md#def-connected-component) of the [forest](../chapters/trees.llms.md#def-forest) $F$ of [Example: A forest of four trees](../chapters/trees.llms.md#exm-forest) is a tree. The components have 1, 1, 2, and 4 vertices, so they have 0, 0, 1, and 3 edges. $F$ has 8 vertices and $0 + 0 + 1 + 3 = 4$ edges.

> **NOTE:**
>
> **Example 15 (Too many edges for a tree)** The [graph](../chapters/graphs.llms.md#def-graph-vertices-edges) $H$ of [Figure](../chapters/trees.llms.md#fig-trees-or-not) is [connected](../chapters/walks.llms.md#def-connected) and has 5 [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) and 5 [edges](../chapters/graphs.llms.md#def-graph-vertices-edges). A [tree](../chapters/trees.llms.md#def-tree) with 5 vertices has 4 edges, by [Theorem 1](#thm-tree-edges), so $H$ is not a tree. The count rules out a tree without finding the [cycle](../chapters/walks.llms.md#def-graph-cycle) in $H$.

> **NOTE:**
>
> **Exercise 3 (Joining two phone trees)** Two clubs each pass news by phone along a [rooted tree](#def-rooted-tree). The first club has 4 members, and the second has 5. The clubs merge. Someone from neither club joins as president, and calls the two members who used to hear the news first.
>
> How many calls does it now take to reach everyone?

> **NOTE:**
>
> *Solution 3*. By [Theorem 1](#thm-tree-edges), the old phone [trees](../chapters/trees.llms.md#def-tree) need $3$ and $4$ calls. The president makes $2$ more, so it takes $3 + 4 + 2 = 9$ calls.
>
> The merged club has $1 + 4 + 5 = 10$ members, so the answer is again one less than the number of members.

> **NOTE:**
>
> **Theorem 2 (A rooted tree is its root joined to the subtrees of its children)** Let $c_1, \ldots, c_j$ be the [children](#def-tree-child) of the root $r$ of a [rooted tree](#def-rooted-tree) $T$, and let $T_i$ be the [subtree](#def-subtree) of $T$ rooted at $c_i$. Each [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) other than $r$ is in exactly one $T_i$. Each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) of $T$ either joins $r$ to one of its $j$ children or is in exactly one $T_i$. If $T$ has $n$ vertices and $T_i$ has $n_i$, then
>
> $$n = 1 + n_1 + \cdots + n_j.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. **[Vertices](../chapters/graphs.llms.md#def-graph-vertices-edges).** Let $v \ne r$ be a vertex, and let $r, x_1, \ldots, x_k = v$ be the [path](../chapters/walks.llms.md#def-graph-path) from $r$ to $v$. By [Theorem: A tree has exactly one path between two vertices](../chapters/trees.llms.md#thm-tree-paths), it is the only one, and the path from $r$ to each $x_m$ is $r, x_1, \ldots, x_m$. So the [parent](#def-tree-parent) of $x_1$ is $r$, and the parent of each later $x_m$ is $x_{m - 1}$, which is not $r$. So $x_1$ is the only [child](#def-tree-child) of $r$ on the path. Let $c_i$ be that child. Then $v$ is in $T_i$ and in no other [subtree](#def-subtree) $T_1, \ldots, T_j$.
>
> Counting $r$ and the vertices of each $T_i$ gives [Equation 2](#eq-root-and-subtrees).

> **NOTE:**
>
> *Proof* (continued). **[Edges](../chapters/graphs.llms.md#def-graph-vertices-edges).** By [Lemma 1](#lem-parent-edge), each edge joins a [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) $w$ to its [parent](#def-tree-parent) $u$.
>
> - If $u = r$, then $w$ is a [child](#def-tree-child) of $r$, and the edge joins $r$ to that child.
> - If $u \ne r$, then $u$ is in exactly one [subtree](#def-subtree) $T_i$. The [path](../chapters/walks.llms.md#def-graph-path) from $r$ to $w$ goes through $u$, so $w$ is in $T_i$ too. So the edge is in $T_i$ and in no other subtree.
>
> Each [child](#def-tree-child) of $r$ is joined to $r$ by one edge, so exactly $j$ edges join $r$ to its [children](#def-tree-child).

> **NOTE:**
>
> **Example 16 (The three subtrees of the phone tree)** The root $a$ of the phone [tree](../chapters/trees.llms.md#def-tree) of [Example 1](#exm-phone-tree) has three [children](#def-tree-child): $b$, $c$, and $d$. [Figure 7](#fig-root-and-subtrees) draws the [subtrees](#def-subtree) rooted at them, which have 3, 1, and 3 [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges). So the tree has $1 + 3 + 1 + 3 = 8$ vertices, by [Theorem 2](#thm-root-and-subtrees).
>
> [![The phone tree with root a at the top. A box surrounds each of the three subtrees below it: b with its children e and f, c alone, and d with its child g and grandchild h. Three edges join a to b, c, and d.](../images/trees-root-subtrees.svg)](../images/trees-root-subtrees.svg "Figure 7: The phone tree, with a box around the subtree of each child of the root.")
>
> Figure 7: The phone [tree](../chapters/trees.llms.md#def-tree), with a box around the [subtree](#def-subtree) of each [child](#def-tree-child) of the root.

> **NOTE:**
>
> *Proof* (a second one, that a tree with $n$ vertices has $n - 1$ edges). [Theorem 2](#thm-root-and-subtrees) gives another proof of [Theorem 1](#thm-tree-edges), by [strong induction](https://morrison-lab.github.io/mcs/chapters/induction.html#def-strong-induction) on $n$.
>
> A [tree](../chapters/trees.llms.md#def-tree) with one [vertex](../chapters/graphs.llms.md#def-graph-vertices-edges) has no [edges](../chapters/graphs.llms.md#def-graph-vertices-edges), since a tree has no [loops](../chapters/graphs.llms.md#def-graph-loop).
>
> Now let $T = (V, E)$ be a tree with $n \ge 2$ vertices, and suppose that the claim holds for every tree with fewer vertices. Choose a root, and let $T_1, \ldots, T_j$ be the [subtrees](#def-subtree) of its [children](#def-tree-child), with $n_1, \ldots, n_j$ vertices and edge sets $E_1, \ldots, E_j$. By [Remark 1](#rem-subtree-tree), each $T_i$ is a tree, and it has fewer vertices than $T$.

> **NOTE:**
>
> *Proof* (continued). So by [Theorem 2](#thm-root-and-subtrees) and the induction hypothesis,
>
> $$\begin{aligned}
> {\mathopen{}\left|E\right|\mathclose{}}
> &= j + {\mathopen{}\left|E_1\right|\mathclose{}} + \cdots + {\mathopen{}\left|E_j\right|\mathclose{}}
> && \text{(split at the root)}
> \\&= j + (n_1 - 1) + \cdots + (n_j - 1)
> && \text{(induction hypothesis)}
> \\&= n_1 + \cdots + n_j
> && \text{($j$ terms of $-1$ cancel $j$)}
> \\&= n - 1.
> && \text{(count of the vertices)}
> \end{aligned}
> \tag{3}$$

# 3 Full $m$-ary trees

> **NOTE:**
>
> **Exercise 4 (A tournament of three-player games)** A game club holds a knockout tournament for 81 players of a three-player game. Each game has three players, the winner goes on to a game in the next round, and the other two are out. The first round has 27 games, and the tournament ends with one game whose winner is the champion. How many games are played in all?

> **NOTE:**
>
> *Solution 4*. Each game puts exactly two players out, and every player except the champion goes out in exactly one game. So the $81 - 1 = 80$ players who go out take $80 / 2 = 40$ games. Round by round, there are $27 + 9 + 3 + 1 = 40$ games.

> **NOTE:**
>
> **Definition 11 (**$m$-ary tree) Let $m$ be a positive integer. A rooted tree ([Definition 1](#def-rooted-tree)) is an $m$-ary tree [\[3\]](#ref-wikipedia_m_ary_tree) if every vertex has at most $m$ children ([Definition 3](#def-tree-child)). The name follows *binary* ($m = 2$) and *ternary* ($m = 3$), from the Latin suffix *-arius*, “of so many”.

> **NOTE:**
>
> **Example 17 (The phone tree is 3-ary)** In the phone [tree](../chapters/trees.llms.md#def-tree) of [Example 1](#exm-phone-tree), drawn in [Figure 1](#fig-phone), $a$ has 3 [children](#def-tree-child), $b$ has 2, and $d$ and $g$ have 1 each. Every vertex has at most 3 children, so it is a 3-ary tree ([Definition 11](#def-m-ary-tree)).

> **NOTE:**
>
> **Definition 12 (Full** $m$-ary tree) Let $m$ be a positive integer. A rooted tree ([Definition 1](#def-rooted-tree)) is a **[full](https://en.wiktionary.org/wiki/full)** $m$-ary tree [\[3\]](#ref-wikipedia_m_ary_tree) if every internal vertex ([Definition 7](#def-internal-vertex)) has exactly $m$ children ([Definition 3](#def-tree-child)). A full $m$-ary tree is an $m$-ary tree ([Definition 11](#def-m-ary-tree)), since a leaf has no children.

> **NOTE:**
>
> **Example 18 (The phone tree is not full)** The [internal vertices](#def-internal-vertex) of the phone [tree](../chapters/trees.llms.md#def-tree) of [Example 17](#exm-m-ary-tree) have 3, 2, 1, and 1 [children](#def-tree-child). They have different numbers of children, so the phone tree is not a [full](#def-full-m-ary-tree) $m$-ary tree for any $m$.
>
> [Figure 1](#fig-phone) draws the phone tree.

> **NOTE:**
>
> **Example 19 (A tournament as a full 3-ary tree)** The games and players of the 81-player tournament of [Exercise 4](#exr-three-player-games) form a [rooted tree](#def-rooted-tree), with the final game as the root.
>
> - The [children](#def-tree-child) of a game in round 2 or later are the three games of the round before whose winners play in it.
> - The children of a game in round 1 are its three players, which are the [leaves](#def-tree-leaf).
>
> Every [internal vertex](#def-internal-vertex) is a game with exactly 3 children, so the tree is a [full 3-ary tree](#def-full-m-ary-tree).

> **NOTE:**
>
> **Example 20 (A tournament of 9 players)** [Figure 8](#fig-full-3-ary) draws the [full 3-ary tree](#def-full-m-ary-tree) of a knockout tournament of 9 players in three-player games. Its 4 [internal vertices](#def-internal-vertex) are the games, and its 9 [leaves](#def-tree-leaf) are the players.
>
> [![A rooted tree in three rows, labeled final, round 1, and players. The root, a black dot in the final row, has three black children in the round 1 row. Each of them has three white children in the players row, nine white dots in all.](../images/trees-full-3-ary.svg)](../images/trees-full-3-ary.svg "Figure 8: A knockout tournament of 9 players in three-player games. Black dots are games and white dots are players.")
>
> Figure 8: A knockout tournament of 9 players in three-player games. Black dots are games and white dots are players.

> **NOTE:**
>
> **Theorem 3 (Counting the vertices of a full** $m$-ary tree) A full $m$-ary tree ([Definition 12](#def-full-m-ary-tree)) with $i$ internal vertices ([Definition 7](#def-internal-vertex)) has
>
> $$n = m i + 1 \text{ vertices}
> \quad\text{and}\quad
> l = (m - 1) i + 1 \text{ leaves}$$
>
> ([Definition 6](#def-tree-leaf)).

> **NOTE:**
>
> *Proof*. Let $r$ be the root. Every vertex other than $r$ has exactly one parent ([Definition 2](#def-tree-parent)). That parent has a child, so it is an internal vertex. So the sets of children of the $i$ internal vertices have no vertex in common, and together they hold every vertex except $r$. Each of these $i$ sets has $m$ vertices, so $n - 1 = m i$, and $n = m i + 1$.
>
> A leaf has no children, and an internal vertex has at least one. So every vertex is exactly one of the two, and
>
> $$\begin{aligned}
> l
> &= n - i
> \\&= (m i + 1) - i
> \\&= (m - 1) i + 1.
> \end{aligned}$$

> **NOTE:**
>
> **Example 21 (Counting games from players)** Take the full 3-ary tree of the tournament in [Example 19](#exm-full-m-ary-tree). Its internal vertices are the games, and its $l = 81$ leaves are the players. By [Theorem 3](#thm-full-m-ary-count), $81 = (3 - 1) i + 1$, so there are $i = 40$ games, as [Solution 4](#sol-three-player-games) found. The tree has $n = 3 \cdot 40 + 1 = 121$ vertices. The same count works for any number of players that a full 3-ary tree can have as leaves, without listing the rounds.

# 4 Leaves and height

> **NOTE:**
>
> **Exercise 5 (People called in the fourth round)** A coach spreads the news of a canceled game by phone. In the first round, the coach calls at most $3$ people. In each later round, every person called in the round before calls at most $3$ people who have not been called yet.
>
> At most how many people are called in the fourth round?

> **NOTE:**
>
> *Solution 5*. $3^4 = 81$ people. The first round reaches at most $3$ people, and each later round reaches at most $3$ times as many as the round before: at most $9$ in the second round, $27$ in the third, and $81$ in the fourth.

> **NOTE:**
>
> **Theorem 4 (An** $m$-ary tree of height $h$ has at most $m^h$ leaves) Let $m$ be a [positive integer](https://morrison-lab.github.io/mcs/chapters/sets.html#def-positive-integer), and let $T$ be an $m$-ary tree of [height](#def-tree-height) $h$. The number of [leaves](#def-tree-leaf) of $T$ is at most $m$ to the power of its height. If $T$ has $l$ leaves, then
>
> $$l \le m^h.
> \tag{4}$$

> **NOTE:**
>
> *Proof*. We prove by induction on $h$ ([Definition 1 in Mathematical Induction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) that every $m$-ary tree of [height](#def-tree-height) at most $h$ has at most $m^h$ [leaves](#def-tree-leaf).
>
> **Base case.** A tree of height $0$ is a single vertex, which is a leaf, and $m^0$ is $1$.

> **NOTE:**
>
> *Proof* (continued). **Inductive step.** Suppose that every $m$-ary tree of [height](#def-tree-height) at most $h$ has at most $m^h$ [leaves](#def-tree-leaf), and let $T$ be an $m$-ary tree of height at most $h + 1$. If the root of $T$ has no children, then $T$ has only one leaf. A power of a positive integer is at least $1$, so the bound holds.

> **NOTE:**
>
> *Proof* (continued). If the root of $T$ has children, then it is not a [leaf](#def-tree-leaf), so each leaf of $T$ is a leaf of the [subtree](#def-subtree) rooted at one of the root’s children. The [level](#def-tree-level) of each vertex in such a subtree is one less than its level in $T$, so the subtree is an $m$-ary tree of [height](#def-tree-height) at most $h$. By the assumption, each of these subtrees has at most $m^h$ leaves. The root has at most $m$ children, so $T$ has at most $m \cdot m^h = m^{h + 1}$ leaves.
>
> By induction, the statement holds for every $h$, so it holds for a tree whose height is exactly $h$.

> **NOTE:**
>
> **Example 22 (A height that 100 leaves need)**  
>
> Let $T$ be a [3-ary tree](#def-m-ary-tree) with $100$ [leaves](#def-tree-leaf) and [height](#def-tree-height) $h$. By [Theorem 4](#thm-leaf-bound), $100 \le 3^h$. Since $3^4 = 81 < 100 \le 243 = 3^5$, the height is at least $5$.
>
> A phone menu works the same way. If each screen offers at most $3$ choices and the menu leads to $100$ different items, then some item takes at least $5$ choices to reach.

# Definitions on this page

- [Definition 1 (Rooted tree)](#def-rooted-tree)
- [Definition 2 (Parent)](#def-tree-parent)
- [Definition 3 (Child)](#def-tree-child)
- [Definition 4 (Ancestor)](#def-ancestor)
- [Definition 5 (Descendant)](#def-descendant)
- [Definition 6 (Leaf)](#def-tree-leaf)
- [Definition 7 (Internal vertex)](#def-internal-vertex)
- [Definition 8 (Subtree)](#def-subtree)
- [Definition 9 (Level)](#def-tree-level)
- [Definition 10 (Height)](#def-tree-height)
- [Definition 11 (](#def-m-ary-tree)$m$-ary tree)
- [Definition 12 (Full](#def-full-m-ary-tree) $m$-ary tree)

# References

\[1\]

Wikipedia contributors, “Tree (graph theory) — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Tree_(graph_theory)>

\[2\]

L. Sangha, “Discrete math (full course), math 51, santa clara university.” YouTube playlist, 2024. Available: <https://www.youtube.com/playlist?list=PLShth7hrtLHOsT1pv0cvxP00rq1m6vETw>

\[3\]

Wikipedia contributors, “M-ary tree — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/M-ary_tree>

Back to top
