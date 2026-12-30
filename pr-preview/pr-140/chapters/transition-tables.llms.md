# State-Transition Tables

Code

State-transition tables, and running automata in Racket

Published

Last modified: 2026-12-29 19:45:35 (PST)

> **NOTE:**
>
> State-transition tables are added here, beyond Kameron Decker Harris’s Fall 2026 lecture notes and the course’s handout on graph extensions. The examples, the exercises and the Racket functions are new.

# 1 Describing a DFA with a table

> **NOTE:**
>
> **Exercise 1 (Reading a DFA from a table)** A DFA has states $p_0$, $p_1$, $p_2$ and $p_3$, inputs $\mathtt{0}$ and $\mathtt{1}$, initial state $p_0$ and one accepting state, $p_3$. Its transitions are given by this table, in which the entry in the row of a state and the column of an input is the state that the input leads to:
>
> | state | $\mathtt{0}$ | $\mathtt{1}$ |
> |:-----:|:------------:|:------------:|
> | $p_0$ |    $p_0$     |    $p_1$     |
> | $p_1$ |    $p_0$     |    $p_2$     |
> | $p_2$ |    $p_3$     |    $p_2$     |
> | $p_3$ |    $p_3$     |    $p_3$     |
>
> Does this DFA accept the string $\mathtt{0101100}$?

> **NOTE:**
>
> *Solution 1*. Start at $p_0$ and look up one entry for each input:
>
> | input |  | $\mathtt{0}$ | $\mathtt{1}$ | $\mathtt{0}$ | $\mathtt{1}$ | $\mathtt{1}$ | $\mathtt{0}$ | $\mathtt{0}$ |
> |:---|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
> | state | $p_0$ | $p_0$ | $p_1$ | $p_0$ | $p_1$ | $p_2$ | $p_3$ | $p_3$ |
>
> The run ([Definition: Run](../chapters/automata.llms.md#def-run)) ends at $p_3$, which is accepting, so the DFA accepts $\mathtt{0101100}$ ([Definition: Accepting a string](../chapters/dfa.llms.md#def-accept)).

> **NOTE:**
>
> **Definition 1 (State-transition table)** The **[state-transition table](https://en.wikipedia.org/wiki/State-transition_table)** [\[1\]](#ref-wikipedia_state_transition_table) of a DFA $M = (S, \Sigma, \delta, s_0, F)$ ([Definition: Deterministic finite automaton (DFA)](../chapters/dfa.llms.md#def-dfa)) is a table with one row for each state and one column for each [input](https://morrison-lab.github.io/mcs/chapters/functions.html#def-argument), and the entry in the row of $s$ and the column of $x$ is $\delta(s, x)$. The initial state is marked with $\to$ and each accepting state with $*$.

> **NOTE:**
>
> **Example 1 (The table of the checker)** The state-transition table ([Definition 1](#def-transition-table)) of the DFA $A$ of [Example: A DFA for every a needing a b](../chapters/dfa.llms.md#exm-pairs-dfa) is
>
> | state          | $\mathtt{a}$ | $\mathtt{b}$ |
> |:---------------|:------------:|:------------:|
> | $\to * \, q_0$ |    $q_1$     |    $q_0$     |
> | $q_1$          |    $q_2$     |    $q_0$     |
> | $q_2$          |    $q_2$     |    $q_2$     |
>
> The row of the dead state ([Definition: Dead state](../chapters/dfa.llms.md#def-dead-state)) $q_2$ is $q_2$ in every column.

> **NOTE:**
>
> **Example 2 (The table of the door)** The state-transition table ([Definition 1](#def-transition-table)) of the door DFA $D$ of [Example: The door as a DFA](../chapters/dfa.llms.md#exm-door-dfa) has four columns, one for each input:
>
> | state        | $\mathtt{o}$ | $\mathtt{c}$ | $\mathtt{l}$ | $\mathtt{u}$ |
> |:-------------|:------------:|:------------:|:------------:|:------------:|
> | $\to$ closed |     open     |    closed    |    locked    |    closed    |
> | $*$ open     |     open     |    closed    |     open     |     open     |
> | locked       |    locked    |    locked    |    locked    |    closed    |
>
> It has $3 \cdot 4 = 12$ entries, one for each pair in $S \times \Sigma$, the same 12 values of $\delta$ as in [Example: The door as a state machine](../chapters/automata.llms.md#exm-door-machine).

# 2 Reading a table as a graph

> **NOTE:**
>
> **Example 3 (What the table’s DFA accepts)** [Figure 1](#fig-110) draws the DFA $W$ of [Exercise 1](#exr-table-trace). Its language ([Definition: Language of an automaton](../chapters/dfa.llms.md#def-automaton-language)) is the set of strings over ${\mathopen{}\left\{\mathtt{0}, \mathtt{1}\right\}\mathclose{}}$ that contain $\mathtt{110}$ as three symbols in a row. Until $\mathtt{110}$ appears, each state records how much of it the last symbols read have matched:
>
> - $p_0$: none of it;
> - $p_1$: the last symbol read is a $\mathtt{1}$ that does not come right after another $\mathtt{1}$, the start of $\mathtt{110}$;
> - $p_2$: the last two symbols read are $\mathtt{11}$;
> - $p_3$: $\mathtt{110}$ has appeared, and $p_3$ is accepting, with both of its arrows leading back to it.
>
> A $\mathtt{0}$ read at $p_1$ goes back to $p_0$, since the $\mathtt{1}$ before that $\mathtt{0}$ does not come right after another $\mathtt{1}$, so the last symbols read match none of $\mathtt{110}$, while a $\mathtt{1}$ read at $p_2$ stays at $p_2$, since a string ending in $\mathtt{111}$ still ends in $\mathtt{11}$. So $W$ accepts $\mathtt{0101100}$, as in [Solution 1](#sol-table-trace), and rejects $\mathtt{101011}$, which does not contain $\mathtt{110}$.
>
> [![Four circles in a row labeled p0, p1, p2 and p3. An arrow from the left, starting at no circle, points to p0. A curved arrow labeled 1 goes from p0 to p1, and a curved arrow labeled 0 goes from p1 back to p0. A straight arrow labeled 1 goes from p1 to p2, and a straight arrow labeled 0 goes from p2 to p3. p0 has a loop labeled 0, p2 has a loop labeled 1, and p3, a double circle, has a loop labeled 0,1.](../images/automata-110.png)](../images/automata-110.png "Figure 1: The DFA W, which accepts the strings that contain \mathtt{110}.")
>
> Figure 1: The DFA $W$, which accepts the strings that contain $\mathtt{110}$.

> **NOTE:**
>
> *Remark 1* (A table is like a labeled adjacency list). The row of a state $s$ in a state-transition table ([Definition 1](#def-transition-table)) lists the ends of the edges that start at $s$ in the state diagram ([Definition: State diagram](../chapters/automata.llms.md#def-state-diagram)), one for each input, like the list of $s$ in an adjacency list ([Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list)) of a directed graph. The table also says which edge has which label, which an adjacency list does not. Every row has exactly ${\mathopen{}\left|\Sigma\right|\mathclose{}}$ entries, as [Remark: Every state has one edge for each input](../chapters/automata.llms.md#rem-out-degree-inputs) says.
>
> The likeness stops when two inputs lead from $s$ to the same state. Then the state diagram has parallel edges ([Definition: Parallel edges](../chapters/graphs.llms.md#def-parallel-edges)), for which [Definition: Adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list) does not define an adjacency list, and the row of $s$ names that state more than once, as the row of $q_2$ in [Example 1](#exm-pairs-table) does.

# 3 Automata in Racket

> **NOTE:**
>
> **Exercise 2 (One step in Racket)** In Racket, the table of the DFA $A$ ([Example 1](#exm-pairs-table)) can be stored as a list with one list for each state, which starts with the state and goes on with a list `(x t)` for each input `x`, where `t` is the state that `x` leads to:
>
> ``` racket
> (define pairs-table
>   '((q0 (#\a q1) (#\b q0))
>     (q1 (#\a q2) (#\b q0))
>     (q2 (#\a q2) (#\b q2))))
>
> (define (step table s x)
>   (second (assoc x (rest (assoc s table)))))
> ```
>
> Here `#\a` is the character a, and `assoc` is as in [Exercise: Looking up a vertex](../chapters/graph-search.llms.md#exr-racket-assoc). What does `(step pairs-table 'q1 #\b)` return?

> **NOTE:**
>
> *Solution 2*. `(assoc 'q1 pairs-table)` is the row `'(q1 (#\a q2) (#\b q0))`, and its rest is `'((#\a q2) (#\b q0))`. `(assoc #\b ...)` finds `'(#\b q0)` in that list, and its second element is `'q0`. So `(step pairs-table 'q1 #\b)` returns `'q0`, which is $\delta(q_1, \mathtt{b})$ ([Example: A DFA for every a needing a b](../chapters/dfa.llms.md#exm-pairs-dfa)).
>
> Racket returns the same values:
>
> ``` racket
> (assoc 'q1 pairs-table)
> ; '(q1 (#\a q2) (#\b q0))
> (rest (assoc 'q1 pairs-table))
> ; '((#\a q2) (#\b q0))
> (step pairs-table 'q1 #\b)
> ; 'q0
> ```

> **NOTE:**
>
> **Example 4 (Running a DFA in Racket)** With `step` as in [Exercise 2](#exr-racket-step), `run` returns the run ([Definition: Run](../chapters/automata.llms.md#def-run)) from a state `s` on a list `xs` of inputs, and `accepts?` says whether a DFA accepts ([Definition: Accepting a string](../chapters/dfa.llms.md#def-accept)) the string whose inputs are the list `xs`:
>
> ``` racket
> (define (run table s xs)
>   (if (empty? xs)
>       (list s)
>       (cons s (run table (step table s (first xs)) (rest xs)))))
>
> (define (accepts? table start accepting xs)
>   (if (member (last (run table start xs)) accepting)
>       #t
>       #f))
> ```
>
> - `(last L)` is the last element of the list `L`.
> - `(member x L)` is `#f` if `x` is not in the list `L`, and a list that is not `#f` if it is.
> - `(string->list w)` is the list of the characters of the string `w`.
>
> `run` returns the runs of [Example: Tracing three strings](../chapters/dfa.llms.md#exm-pairs-accept) on `"abab"` and `"aab"`:
>
> ``` racket
> (run pairs-table 'q0 (string->list "abab"))
> ; '(q0 q1 q0 q1 q0)
> (run pairs-table 'q0 (string->list "aab"))
> ; '(q0 q1 q2 q2)
> ```
>
> $A$ accepts `"abab"` and the empty string $\lambda$, but not `"ba"`:
>
> ``` racket
> (accepts? pairs-table 'q0 '(q0) (string->list "abab"))
> ; #t
> (accepts? pairs-table 'q0 '(q0) (string->list ""))
> ; #t
> (accepts? pairs-table 'q0 '(q0) (string->list "ba"))
> ; #f
> ```
>
> Let $w$ be the string whose symbols are the elements of `xs`, in order. `run` reads the first symbol of $w$ first, as [Definition: Run](../chapters/automata.llms.md#def-run) does, so by [Theorem: A run ends where the extended transition function says](../chapters/automata.llms.md#thm-run-last) the last state of `(run table s xs)` is $\delta^*(s, w)$.

> **NOTE:**
>
> **Example 5 (Checking numerals in Racket)** In the form of [Exercise 2](#exr-racket-step), the DFA of [Solution](../chapters/dfa.llms.md#sol-decimal-numeral) is the table below, with the symbol `'digit` for the input $\mathtt{d}$ and the symbol `'point` for the input $\mathtt{.}$:
>
> ``` racket
> (define numeral-table
>   '((n0 (digit n1) (point n4))
>     (n1 (digit n1) (point n2))
>     (n2 (digit n3) (point n4))
>     (n3 (digit n3) (point n4))
>     (n4 (digit n4) (point n4))))
> ```
>
> To check real text, `classify` turns each character into an input, and `numeral?` runs the DFA with `accepts?` from [Example 4](#exm-racket-run):
>
> ``` racket
> (define (classify c)
>   (cond [(char<=? #\0 c #\9) 'digit]
>         [(char=? c #\.) 'point]
>         [else 'other]))
>
> (define (numeral? text)
>   (let ([xs (map classify (string->list text))])
>     (and (not (member 'other xs))
>          (accepts? numeral-table 'n0 '(n1 n3) xs))))
> ```
>
> - `(char<=? #\0 c #\9)` is true when the character `c` is one of the ten digits 0 to 9.
> - `(cond [test1 a] [test2 b] [else c])` returns `a` if `test1` is true, otherwise `b` if `test2` is true, and otherwise `c`.
> - `(map f L)` applies `f` to each element of the list `L`.
> - `(and p q)` is `#f` if `p` is `#f`, and is `q` otherwise.
>
> A character that is neither a digit nor a point is classified `'other`, which is not an input of the DFA, so `numeral?` returns `#f` for any text that contains one, without running the DFA. Applied to eight strings, `numeral?` returns:
>
> ``` racket
> (map numeral? '("3.14" "2026" "7." ".5" "1.2.3" "d.d" "-3" "\u00BD"))
> ; '(#t #t #f #f #f #f #f #f)
> ```
>
> `"3.14"` and `"2026"` are numerals, and the others are not. The letter d in `"d.d"` is classified `'other`, not `'digit`, and so is the one character of `"\u00BD"`, the fraction one half, even though Racket’s `char-numeric?` counts it as numeric.

> **NOTE:**
>
> - Margaret Fleck’s [*Building Blocks for Theoretical Computer Science*](https://mfleck.cs.illinois.edu/building-blocks/index-sp2020.html) covers state diagrams in Chapter 19.
> - Miller’s [*Discrete Mathematics for Computer Science*](https://icsatkcc.github.io/DM4CS/dm4cs.html) covers [finite-state automata](https://icsatkcc.github.io/DM4CS/s-finite-state-automata.html) in Section 17.3 and [their relation to regular languages](https://icsatkcc.github.io/DM4CS/sec-FSA-and-Regular-Languages.html) in Section 17.4.

> **NOTE:**
>
> - Jeff Erickson’s [*Models of Computation* notes](https://jeffe.cs.illinois.edu/teaching/algorithms/), for the University of Illinois course CS 374, cover strings, regular languages, and deterministic and nondeterministic finite automata in more depth.
> - Alan Doerr and Kenneth Levasseur’s [*Applied Discrete Structures*](https://discretemath.org/) treats automata as algebraic structures in Chapter 14.
> - Michael Sipser’s [*Introduction to the Theory of Computation*](https://math.mit.edu/~sipser/book.html) (3rd ed., Cengage, 2012), a standard upper-division textbook, covers finite automata, nondeterminism, regular expressions and nonregular languages in Chapter 1, then goes on to context-free languages, Turing machines, computability and complexity.
> - Anil Maheshwari and Michiel Smid’s [*Introduction to Theory of Computation*](https://cglab.ca/~michiel/TheoryOfComputation/), a free textbook for their course at Carleton University, covers deterministic and nondeterministic finite automata, regular expressions and the pumping lemma in Chapter 2, with exercises at the end of the chapter, then goes on to context-free languages, Turing machines, decidability and complexity.
> - Marco Morazán’s [*Programming-Based Formal Languages and Automata Theory: Design, Implement, Validate, and Prove*](https://doi.org/10.1007/978-3-031-43973-5) (Springer, 2024) teaches the theory by programming: readers build and test automata in FSM, a language embedded in [Racket](https://racket-lang.org/). It is a commercial book, not free. The Racket website lists it among its [books](https://racket-lang.org/books.html).

# Definitions on this page

- [Definition 1 (State-transition table)](#def-transition-table)

# References

\[1\]

Wikipedia contributors, “State-transition table — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/State-transition_table>

Back to top
