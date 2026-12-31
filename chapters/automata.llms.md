# State Machines

Code

State machines and their state diagrams, and runs

Published

Last modified: 2026-12-31 11:44:41 (PST)

> **NOTE:**
>
> The topics of the State Machines and Finite Automata pages follow the course calendar, and their order follows Kameron Decker Harris’s Fall 2026 lecture notes introducing the theory of computation. These on this page come from those notes:
>
> - the three parts of the theory of computation, computability, complexity and automata theory, with the halting problem and the P versus NP problem as examples of the first two;
> - automata as the precise form of “computer”, and the question of whether a machine accepts a string as the precise form of “problem”;
> - a state machine drawn as a directed graph, with an arrow into the initial state and a double circle for an accepting state.
>
> These follow the course’s handout on graph extensions:
>
> - a finite automaton seen as a directed graph whose vertices are states and whose labeled edges are transitions, with a start state and accepting states;
> - reading a string one symbol at a time, following the edge labeled with each symbol.
>
> The transition function, runs and the extended transition function are added here. The examples, the exercises and the proofs are new.

# 1 States, inputs, and transitions

> **NOTE:**
>
> **Exercise 1 (A door with a lock)** A door is always in one of three conditions: closed, open or locked. Four actions can be done to it:
>
> - `o`: push it open, which opens a closed door and does nothing to a locked or an open one;
> - `c`: shut it, which closes an open door and does nothing otherwise;
> - `l`: turn the key to lock, which locks a closed door and does nothing otherwise;
> - `u`: turn the key to unlock, which unlocks a locked door, leaving it closed, and does nothing otherwise.
>
> The door starts closed, and these actions are done in this order:
>
> $$\mathtt{o}, \mathtt{l}, \mathtt{c}, \mathtt{l}, \mathtt{o}, \mathtt{u}, \mathtt{o}.$$
>
> In which condition is the door at the end?

> **NOTE:**
>
> *Solution 1*. Follow the door one action at a time:
>
> | action    |        | `o`  | `l`  |  `c`   |  `l`   |  `o`   |  `u`   | `o`  |
> |:----------|:------:|:----:|:----:|:------:|:------:|:------:|:------:|:----:|
> | condition | closed | open | open | closed | locked | locked | closed | open |
>
> The first `l` does nothing, because the door is open, and the second `o` does nothing, because the door is locked. At the end the door is open.

> **NOTE:**
>
> *Remark 1* (Where state machines come from). The [theory of computation](https://en.wikipedia.org/wiki/Theory_of_computation) [\[1\]](#ref-wikipedia_theory_of_computation) asks what computers can do. It has three parts:
>
> - *[computability theory](https://morrison-lab.github.io/acc/computability.html)* asks which problems a computer can solve at all. For example, no program can [decide](https://morrison-lab.github.io/acc/computability.html#def-decidable), for every program $P$ and input $I$, whether $P$ stops when it runs on $I$; this is the [halting problem](https://morrison-lab.github.io/acc/computability.html#def-halting-problem) [\[2\]](#ref-wikipedia_halting_problem).
> - *[complexity theory](https://morrison-lab.github.io/acc/)* asks how much time the problems that can be solved need. Whether every problem whose answers can be checked quickly can also be solved quickly is the [P versus NP problem](https://morrison-lab.github.io/acc/p-and-np.html#rem-p-vs-np) [\[3\]](#ref-wikipedia_p_versus_np_problem), which no one had solved as of 2026.
> - *[automata theory](https://morrison-lab.github.io/afl/)* makes “computer” and “problem” precise, so that the other two parts can prove things about them. A computer becomes an [abstract machine](https://en.wikipedia.org/wiki/Abstract_machine), called an *automaton* (plural *automata*), and a problem becomes the question of which strings ([Definition 4 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)) the machine answers yes for.
>
> The halting problem and the P versus NP problem are about machines that can do anything a general program can, called [Turing machines](https://morrison-lab.github.io/acc/models-of-computation.html#def-turing-machine) [\[4\]](#ref-wikipedia_turing_machine). This chapter studies the simplest automata, which remember only one of finitely many situations. They are far less powerful than Turing machines, and cannot model a general program.

> **NOTE:**
>
> **Definition 1 (State machine)** A **state machine** $M = (S, \Sigma, \delta, s_0)$ is a [4-tuple](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) of these four parts [\[5\]](#ref-wiktionary_state_machine):
>
> - a nonempty [finite set](https://morrison-lab.github.io/mcs/chapters/cardinality.html#def-finite-set) $S$, whose [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) are called *states*;
> - an [alphabet](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-alphabet) $\Sigma$, whose symbols are called *inputs*;
> - a [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) $\delta : S \times \Sigma \to S$ on the [Cartesian product](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-cartesian-product) $S \times \Sigma$, called the *transition function*;
> - an *initial state* $s_0 \in S$.
>
> We [denote](https://morrison-lab.github.io/mcs/chapters/expressions-algorithms.html#def-denotes) the state machine by
>
> $$M = (S, \Sigma, \delta, s_0).
> \tag{1}$$
>
> When $M$ is in state $s$ and reads the input $x$, it moves to the state $\delta(s, x)$. Names and [tuples](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-tuple) for these machines vary between sources: for example, the finite-state machines of [\[6\]](#ref-wikipedia_finite_state_machine) also carry a [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of final states in the tuple.

> **NOTE:**
>
> **Example 1 (The door as a state machine)** The door of [Exercise 1](#exr-door-presses) is a state machine ([Definition 1](#def-state-machine)) with
>
> - states $S = {\mathopen{}\left\{\text{closed}, \text{open}, \text{locked}\right\}\mathclose{}}$;
> - inputs $\Sigma = {\mathopen{}\left\{\mathtt{o}, \mathtt{c}, \mathtt{l}, \mathtt{u}\right\}\mathclose{}}$;
> - initial state $s_0 = \text{closed}$;
> - the transition function $\delta$ with
>
> $$\begin{aligned}
> \delta(\text{closed}, \mathtt{o}) &= \text{open},
> & \delta(\text{closed}, \mathtt{c}) &= \text{closed},
> \\
> \delta(\text{closed}, \mathtt{l}) &= \text{locked},
> & \delta(\text{closed}, \mathtt{u}) &= \text{closed},
> \\
> \delta(\text{open}, \mathtt{o}) &= \text{open},
> & \delta(\text{open}, \mathtt{c}) &= \text{closed},
> \\
> \delta(\text{open}, \mathtt{l}) &= \text{open},
> & \delta(\text{open}, \mathtt{u}) &= \text{open},
> \\
> \delta(\text{locked}, \mathtt{o}) &= \text{locked},
> & \delta(\text{locked}, \mathtt{c}) &= \text{locked},
> \\
> \delta(\text{locked}, \mathtt{l}) &= \text{locked},
> & \delta(\text{locked}, \mathtt{u}) &= \text{closed}.
> \end{aligned}$$
>
> The set $S \times \Sigma$ has $3 \cdot 4 = 12$ pairs, and $\delta$ gives one state for each of them, including the pairs where the action does nothing, such as $\delta(\text{locked}, \mathtt{o}) = \text{locked}$.

# 2 State diagrams

> **NOTE:**
>
> **Definition 2 (State diagram)** The **[state diagram](https://en.wiktionary.org/wiki/state_diagram)** [\[7\]](#ref-wikipedia_state_diagram) of a state machine $M = (S, \Sigma, \delta, s_0)$ ([Definition 1](#def-state-machine)) is the directed graph ([Definition: Directed graph (digraph)](../chapters/graphs.llms.md#def-directed-graph)) with
>
> - vertex set $S$;
> - for each state $s$ and each input $x$, one edge from $s$ to $\delta(s, x)$, labeled $x$.
>
> The labels are extra data attached to the edges: the directed graph itself is only its vertices and edges. It is drawn with an extra arrow, which starts at no state, pointing to the initial state $s_0$. Two inputs $x \ne y$ with $\delta(s, x) = \delta(s, y)$ give parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)) of the directed graph, which are drawn as one arrow labeled with all of their inputs.

> **NOTE:**
>
> **Example 2 (The state diagram of the door)** [Figure 1](#fig-door) is the state diagram ([Definition 2](#def-state-diagram)) of the door ([Example 1](#exm-door-machine)). The loop at closed is labeled $\mathtt{c}, \mathtt{u}$: it stands for two parallel loops, one labeled $\mathtt{c}$ and one labeled $\mathtt{u}$, since $\delta(\text{closed}, \mathtt{c}) = \delta(\text{closed}, \mathtt{u}) = \text{closed}$.
>
> [![Three circles in a row labeled locked, closed and open, with closed in the middle. An arrow from below, starting at no circle, points to closed. Arrows labeled o go from closed to open, c from open to closed, l from closed to locked, and u from locked to closed. Closed has a loop labeled c,u, open has a loop labeled o,l,u, and locked has a loop labeled o,c,l.](../images/automata-door.png)](../images/automata-door.png "Figure 1: The state diagram of the door.")
>
> Figure 1: The state diagram of the door.

> **NOTE:**
>
> *Remark 2* (Every state has one edge for each input). In the state diagram ([Definition 2](#def-state-diagram)) of a state machine with inputs $\Sigma$, each state $s$ is the start of exactly one edge labeled $x$ for each input $x$, because $\delta(s, x)$ is one state. So every state has out-degree ([Definition: Out-degree](../chapters/graphs.llms.md#def-out-degree)) ${\mathopen{}\left|\Sigma\right|\mathclose{}}$, counting each label of a drawn arrow as its own edge. In [Figure 1](#fig-door) every state has out-degree 4. The in-degrees ([Definition: In-degree](../chapters/graphs.llms.md#def-in-degree)) add up to the same total, $3 \cdot 4 = 12$, as [Theorem: Degrees in a directed graph](../chapters/graphs.llms.md#thm-directed-degrees) says.

# 3 Runs

> **NOTE:**
>
> **Exercise 2 (Following the door)** The door ([Example 1](#exm-door-machine)) starts closed, and these actions are done in this order:
>
> $$\mathtt{l}, \mathtt{o}, \mathtt{u}, \mathtt{o}, \mathtt{l}.$$
>
> Write down the whole sequence of conditions the door passes through, starting with the condition it is in before the first action.

> **NOTE:**
>
> *Solution 2*. The sequence starts with closed, and each later condition is $\delta$ of the condition before it and the action:
>
> $$\begin{aligned}
> \delta(\text{closed}, \mathtt{l}) &= \text{locked},
> \\
> \delta(\text{locked}, \mathtt{o}) &= \text{locked},
> \\
> \delta(\text{locked}, \mathtt{u}) &= \text{closed},
> \\
> \delta(\text{closed}, \mathtt{o}) &= \text{open},
> \\
> \delta(\text{open}, \mathtt{l}) &= \text{open}.
> \end{aligned}$$
>
> So the sequence is
>
> $$\text{closed}, \text{locked}, \text{locked}, \text{closed}, \text{open}, \text{open}:$$
>
> six conditions for five actions. In [Figure 1](#fig-door), they are the states met by following, from closed, the arrows labeled $\mathtt{l}$, $\mathtt{o}$, $\mathtt{u}$, $\mathtt{o}$ and $\mathtt{l}$ in turn.

> **NOTE:**
>
> **Definition 3 (Run)** Let $M = (S, \Sigma, \delta, s_0)$ be a state machine ([Definition 1](#def-state-machine)), let $s \in S$, and let $w = x_1 x_2 \cdots x_n$ be a string ([Definition 4 in Recursion (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)) of $n \ge 0$ inputs $x_i \in \Sigma$. The **[run](https://en.wiktionary.org/wiki/run)** of $M$ on $w$ from $s$ [\[8\]](#ref-wikipedia_deterministic_finite_automaton) is the sequence of states
>
> $$r_0, r_1, \ldots, r_n$$
>
> with $r_0 = s$ and $r_i = \delta(r_{i - 1}, x_i)$ for $i = 1, \ldots, n$. The run of $M$ on $w$, with no state named, is the run from the initial state $s_0$.

> **NOTE:**
>
> **Example 3 (A run of the door)** The run ([Definition 3](#def-run)) of the door ([Example 1](#exm-door-machine)) on the string $\mathtt{oclu}$ is
>
> $$\text{closed}, \text{open}, \text{closed}, \text{locked}, \text{closed},$$
>
> since $\delta(\text{closed}, \mathtt{o}) = \text{open}$, $\delta(\text{open}, \mathtt{c}) = \text{closed}$, $\delta(\text{closed}, \mathtt{l}) = \text{locked}$ and $\delta(\text{locked}, \mathtt{u}) = \text{closed}$. The string has 4 inputs, and the run has 5 states. The run on the empty string $\lambda$ is the one state closed.

> **NOTE:**
>
> **Definition 4 (Extended transition function)**  
>
> Let $M = (S, \Sigma, \delta, s_0)$ be a [state machine](#def-state-machine). Its **extended transition function** $\delta^* : S \times \Sigma^* \to S$ is the [function](https://morrison-lab.github.io/mcs/chapters/functions.html#def-function) that gives the state that $M$ reaches from a state $s$ by reading a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $w \in \Sigma^*$ [\[8\]](#ref-wikipedia_deterministic_finite_automaton), [\[9\]](#ref-wikipedia_extended_transition_function). It is defined recursively, following the [recursive definition](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition) of $\Sigma^*$:
>
> - [base case](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-recursive-definition): $\delta^*(s, \lambda) = s$;
> - recursive rule: if $w \in \Sigma^*$ and $x \in \Sigma$, then $\delta^*(s, w x) = \delta\mathopen{}\left(\delta^*(s, w), x\right)\mathclose{}$.

> **NOTE:**
>
> **Example 4 (Unfolding the extended transition function)** For the door ([Example 1](#exm-door-machine)), the recursive rule of [Definition 4](#def-extended-transition) peels off the last input three times:
>
> $$\begin{aligned}
> \delta^*(\text{closed}, \mathtt{lou})
> &= \delta\mathopen{}\left(\delta^*(\text{closed}, \mathtt{lo}), \mathtt{u}\right)\mathclose{}
> \\&= \delta\mathopen{}\left(\delta\mathopen{}\left(\delta^*(\text{closed}, \mathtt{l}), \mathtt{o}\right)\mathclose{}, \mathtt{u}\right)\mathclose{}
> \\&= \delta\mathopen{}\left(\delta\mathopen{}\left(\delta\mathopen{}\left(\delta^*(\text{closed}, \lambda), \mathtt{l}\right)\mathclose{}, \mathtt{o}\right)\mathclose{}, \mathtt{u}\right)\mathclose{}.
> \end{aligned}$$
>
> The base case gives $\delta^*(\text{closed}, \lambda) = \text{closed}$, and then evaluating from the inside out,
>
> $$\begin{aligned}
> \delta\mathopen{}\left(\delta\mathopen{}\left(\delta(\text{closed}, \mathtt{l}), \mathtt{o}\right)\mathclose{}, \mathtt{u}\right)\mathclose{}
> &= \delta\mathopen{}\left(\delta(\text{locked}, \mathtt{o}), \mathtt{u}\right)\mathclose{}
> \\&= \delta(\text{locked}, \mathtt{u})
> \\&= \text{closed}.
> \end{aligned}$$
>
> So $\delta^*(\text{closed}, \mathtt{lou}) = \text{closed}$.

> **NOTE:**
>
> **Theorem 1 (A run ends where the extended transition function says)** Let $M = (S, \Sigma, \delta, s_0)$ be a state machine ([Definition 1](#def-state-machine)), let $s \in S$, and let $r_0, \ldots, r_n$ be the run ([Definition 3](#def-run)) of $M$ on a string $w = x_1 \cdots x_n$ from $s$. Then
>
> $$r_n = \delta^*(s, w),$$
>
> where $\delta^*$ is the extended transition function ([Definition 4](#def-extended-transition)).

> **NOTE:**
>
> *Proof*. We show, by induction ([Definition 1 in Mathematical Induction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) on $k = 0, 1, \ldots, n$, that $r_k = \delta^*(s, x_1 \cdots x_k)$, where $x_1 \cdots x_0$ is the empty string $\lambda$.
>
> **Base case.** For $k = 0$, $r_0 = s = \delta^*(s, \lambda)$, by [Definition 3](#def-run) and the base case of [Definition 4](#def-extended-transition).
>
> **Inductive step.** Suppose $r_{k - 1} = \delta^*(s, x_1 \cdots x_{k - 1})$ for some $k$ with $1 \le k \le n$. Then
>
> $$\begin{aligned}
> r_k
> &= \delta(r_{k - 1}, x_k)
> && \text{(definition of the run)}
> \\&= \delta\mathopen{}\left(\delta^*(s, x_1 \cdots x_{k - 1}), x_k\right)\mathclose{}
> && \text{(induction hypothesis)}
> \\&= \delta^*(s, x_1 \cdots x_{k - 1} x_k).
> && \text{(recursive rule for } \delta^* \text{)}
> \end{aligned}$$
>
> By induction, the equation holds for every $k \le n$, and $k = n$ gives $r_n = \delta^*(s, w)$.

> **NOTE:**
>
> **Theorem 2 (Exactly one walk from a state spells a given string, and its vertices are the run)** Let $M = (S, \Sigma, \delta, s_0)$ be a [state machine](#def-state-machine), let $s \in S$, and let $w = x_1 \cdots x_n$ be a string over $\Sigma$. In the [state diagram](#def-state-diagram) of $M$, there is exactly one [walk](../chapters/walks.llms.md#def-walk) $v_0, e_1, v_1, \ldots, e_n, v_n$ from $s$ in which each [edge](../chapters/graphs.llms.md#def-graph-vertices-edges) $e_i$ is labeled $x_i$, and its [vertices](../chapters/graphs.llms.md#def-graph-vertices-edges) are the [run](#def-run) of $M$ on $w$ from $s$:
>
> $$v_0 = s, \qquad v_i = \delta(v_{i - 1}, x_i) \quad \text{for } i = 1, \ldots, n.
> \tag{2}$$

> **NOTE:**
>
> *Proof*. Let $r_0, \ldots, r_n$ be the run of $M$ on $w$ from $s$.
>
> **There is such a walk.** For each $i = 1, \ldots, n$, the state diagram has an edge $e_i$ from $r_{i - 1}$ to $\delta(r_{i - 1}, x_i) = r_i$, labeled $x_i$. So $r_0, e_1, r_1, \ldots, e_n, r_n$ is a walk from $r_0 = s$ whose edges are labeled $x_1, \ldots, x_n$.
>
> **There is only one.** Let $v_0, e_1, v_1, \ldots, e_n, v_n$ be any walk from $s$ with each $e_i$ labeled $x_i$. We show, by induction ([Definition 1 in Mathematical Induction (Mathematics for Computational Sciences)](https://morrison-lab.github.io/mcs/chapters/induction.html#def-proof-by-induction)) on $k$, that $v_k = r_k$ for $k = 0, \ldots, n$. For $k = 0$, $v_0 = s = r_0$. Suppose $v_{k - 1} = r_{k - 1}$ for some $k$ with $1 \le k \le n$. The edge $e_k$ starts at $v_{k - 1} = r_{k - 1}$ and is labeled $x_k$, and the only such edge in the state diagram goes to $\delta(r_{k - 1}, x_k) = r_k$. So $v_k = r_k$. The edge $e_k$ is that one edge, so the edges of the two walks are the same too.

# Definitions on this page

- [Definition 1 (State machine)](#def-state-machine)
- [Definition 2 (State diagram)](#def-state-diagram)
- [Definition 3 (Run)](#def-run)
- [Definition 4 (Extended transition function)](#def-extended-transition)

# References

\[1\]

Wikipedia contributors, “Theory of computation — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Theory_of_computation>

\[2\]

Wikipedia contributors, “Halting problem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Halting_problem>

\[3\]

Wikipedia contributors, “P versus NP problem — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/P_versus_NP_problem>

\[4\]

Wikipedia contributors, “Turing machine — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Turing_machine>

\[5\]

Wiktionary contributors, “State machine — Wiktionary, the free dictionary.” 2026. Available: <https://en.wiktionary.org/wiki/state_machine>

\[6\]

Wikipedia contributors, “Finite-state machine — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Finite-state_machine>

\[7\]

Wikipedia contributors, “State diagram — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/State_diagram>

\[8\]

Wikipedia contributors, “Deterministic finite automaton — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Deterministic_finite_automaton>

\[9\]

Wikipedia contributors, “Extended transition function — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/Extended_transition_function>

Back to top
