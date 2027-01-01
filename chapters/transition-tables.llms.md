# State-Transition Tables

Code

- [Show All Code](javascript:void(0))

- [Hide All Code](javascript:void(0))

- 

  ------------------------------------------------------------------------

- [View Source](javascript:void(0))

State-transition tables, and running automata in Racket

Published

Last modified: 2027-01-01 01:57:51 (PST)

> **NOTE:**
>
> State-transition tables are added here, beyond Kameron Decker Harris’s Fall 2026 lecture notes and the course’s handout on graph extensions. The examples, the exercises and the Racket functions are new.

# 1 Describing a DFA with a table

> **NOTE:**
>
> **Exercise 1 (Reading a DFA from a table)** [Table 1](#tbl-table-trace) gives a [DFA](../chapters/dfa.llms.md#def-dfa) $W$ with initial state $p_0$ and one accepting state, $p_3$.
>
> | state | $\mathtt{0}$ | $\mathtt{1}$ |
> |:-----:|:------------:|:------------:|
> | $p_0$ |    $p_0$     |    $p_1$     |
> | $p_1$ |    $p_0$     |    $p_2$     |
> | $p_2$ |    $p_3$     |    $p_2$     |
> | $p_3$ |    $p_3$     |    $p_3$     |
>
> Table 1: The transitions of $W$: the next state for each state and input.
>
> Does $W$ [accept](../chapters/dfa.llms.md#def-accept) the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) $\mathtt{0101100}$?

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
> **Definition 1 (State-transition table)**  
>
> The **state-transition table** of a [DFA](../chapters/dfa.llms.md#def-dfa) $M = (S, \Sigma, \delta, s_0, F)$ is a table with one row for each state and one column for each [input](../chapters/automata.llms.md#def-state-machine), and the entry in the row of $s$ and the column of $x$ is $\delta(s, x)$ [\[1\]](#ref-wikipedia_state_transition_table). The initial state is marked with $\to$ and each accepting state with $*$.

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
> **Example 2 (The table of the door)** The [state-transition table](#def-transition-table) of the door [DFA](../chapters/dfa.llms.md#def-dfa) $D$ of [Example: The door as a DFA](../chapters/dfa.llms.md#exm-door-dfa) has four columns, one for each input:
>
> | state        | $\mathtt{o}$ | $\mathtt{c}$ | $\mathtt{l}$ | $\mathtt{u}$ |
> |:-------------|:------------:|:------------:|:------------:|:------------:|
> | $\to$ closed |     open     |    closed    |    locked    |    closed    |
> | $*$ open     |     open     |    closed    |     open     |     open     |
> | locked       |    locked    |    locked    |    locked    |    closed    |
>
> It has $3 \cdot 4 = 12$ entries, one for each [ordered pair](https://morrison-lab.github.io/mcs/chapters/cartesian-products.html#def-ordered-pair) in $S \times \Sigma$, the same 12 values of $\delta$ as in [Example: The transition function of the door](../chapters/automata.llms.md#exm-door-transitions).

# 2 Reading a table as a graph

> **NOTE:**
>
> **Example 3 (The state diagram of the table’s DFA)** [Figure 1](#fig-110) is the [state diagram](../chapters/automata.llms.md#def-state-diagram) of the [DFA](../chapters/dfa.llms.md#def-dfa) $W$ of [Exercise 1](#exr-table-trace).
>
> [![Four circles in a row labeled p0, p1, p2 and p3. An arrow from the left, starting at no circle, points to p0. A curved arrow labeled 1 goes from p0 to p1, and a curved arrow labeled 0 goes from p1 back to p0. A straight arrow labeled 1 goes from p1 to p2, and a straight arrow labeled 0 goes from p2 to p3. p0 has a loop labeled 0, p2 has a loop labeled 1, and p3, a double circle, has a loop labeled 0,1.](../images/automata-110.svg)](../images/automata-110.svg "Figure 1: The DFA W, which accepts the strings that contain \mathtt{110}.")
>
> Figure 1: The DFA $W$, which accepts the strings that contain $\mathtt{110}$.

> **NOTE:**
>
> **Example 4 (What the table’s DFA accepts)** The [language of the DFA](../chapters/dfa.llms.md#def-automaton-language) $W$ of [Figure 1](#fig-110) is the [set](https://morrison-lab.github.io/mcs/chapters/sets.html#def-set) of [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that contain $\mathtt{110}$ as three symbols in a row. Each state of $W$ records how much of $\mathtt{110}$ the last symbols read have matched:
>
> - $p_0$: none of it;
> - $p_1$: a $\mathtt{1}$ that does not come right after another $\mathtt{1}$;
> - $p_2$: $\mathtt{11}$;
> - $p_3$, accepting: $\mathtt{110}$ has appeared.
>
> So $W$ [accepts](../chapters/dfa.llms.md#def-accept) $\mathtt{0101100}$ and rejects $\mathtt{101011}$.

> **NOTE:**
>
> **Example 5 (Three choices of arrow in the table’s DFA)** The [DFA](../chapters/dfa.llms.md#def-dfa) $W$ of [Figure 1](#fig-110) watches for $\mathtt{110}$. These three of its arrows do not move it one step closer to $p_3$:
>
> - A $\mathtt{0}$ read at $p_1$ leads back to $p_0$. The last two symbols read are then $\mathtt{10}$, and the symbol before them is not a $\mathtt{1}$, so the last symbols read match none of $\mathtt{110}$.
> - A $\mathtt{1}$ read at $p_2$ stays at $p_2$, since a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) that ends in $\mathtt{111}$ still ends in $\mathtt{11}$.
> - Both inputs read at $p_3$ stay at $p_3$, since $\mathtt{110}$ has already appeared.

> **NOTE:**
>
> *Remark 1* (A table is like a labeled adjacency list). In a [state-transition table](#def-transition-table), the row of a state $s$ gives the ends of the [edges](../chapters/graphs.llms.md#def-directed-graph) that start at $s$ in the [state diagram](../chapters/automata.llms.md#def-state-diagram). So the row is like the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of $s$ in an [adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list) of a [directed graph](../chapters/graphs.llms.md#def-directed-graph).
>
> The table also says which edge has which label, which an adjacency list does not. Each row has exactly ${\mathopen{}\left|\Sigma\right|\mathclose{}}$ entries, one for each input in $\Sigma$, as [Remark: Every state has one edge for each input](../chapters/automata.llms.md#rem-out-degree-inputs) says.

> **NOTE:**
>
> *Remark 2* (Two inputs that lead to the same state). A [state-transition table](#def-transition-table) stops being like an [adjacency list](../chapters/special-graphs.llms.md#def-adjacency-list) when two inputs lead from a state $s$ to the same state. Then the [state diagram](../chapters/automata.llms.md#def-state-diagram) has [parallel edges](../chapters/graphs.llms.md#def-parallel-edges), and an adjacency list is not defined for a [directed graph](../chapters/graphs.llms.md#def-directed-graph) with parallel edges. The row of $s$ names the same state more than once, as the row of $q_2$ in [Example 1](#exm-pairs-table) does.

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
> **Example 6 (Running a DFA in Racket)** The function `run` takes the table of a [DFA](../chapters/dfa.llms.md#def-dfa), a state `s`, and a [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `xs` of inputs. It returns the [run](../chapters/automata.llms.md#def-run) from `s` on `xs` as a list:
>
> Show code
>
> ``` racket
> (define (run table s xs)
>   (if (empty? xs)
>       (list s)
>       (cons s (run table (step table s (first xs)) (rest xs)))))
>
> (run pairs-table 'q0 '(#\a #\b #\a #\b))
> ; '(q0 q1 q0 q1 q0)
> (run pairs-table 'q0 '(#\a #\a #\b))
> ; '(q0 q1 q2 q2)
> ```
>
> `step` and `pairs-table` are from [Exercise 2](#exr-racket-step). The results are [two runs of](../chapters/dfa.llms.md#exm-pairs-accept) $A$.

> **NOTE:**
>
> **Example 7 (Accepting a string in Racket)** `accepts?` takes the table of a [DFA](../chapters/dfa.llms.md#def-dfa), its initial state `start`, the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `accepting` of its accepting states, and a list `xs` of inputs. It returns whether the DFA [accepts](../chapters/dfa.llms.md#def-accept) the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) of those inputs:
>
> Show code
>
> ``` racket
> (define (accepts? table start accepting xs)
>   (if (member (last (run table start xs)) accepting) #t #f))
>
> (accepts? pairs-table 'q0 '(q0) (string->list "abab"))
> ; #t
> (accepts? pairs-table 'q0 '(q0) (string->list ""))
> ; #t
> (accepts? pairs-table 'q0 '(q0) (string->list "ba"))
> ; #f
> ```
>
> The [DFA of `pairs-table`](../chapters/dfa.llms.md#exm-pairs-dfa) rejects the last string.

> **NOTE:**
>
> *Remark 3* (The parts of `accepts?`). `accepts?` in [Example 7](#exm-racket-accepts) and its example calls use `run` from [Example 6](#exm-racket-run) and these functions of Racket:
>
> - `(string->list w)` is the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) of the characters of the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) `w`.
> - `(last L)` is the last [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the list `L`.
> - `(member x L)` is `#f` if `x` is not in the list `L`, and a list that is not `#f` if it is.

> **NOTE:**
>
> *Remark 4* (The last state decides). Let $w$ be the [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) whose symbols are the [elements](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `xs`, in order. The function `run` of [Example 6](#exm-racket-run) reads the first symbol of $w$ first, as the definition of a [run](../chapters/automata.llms.md#def-run) does. So [the last state](../chapters/automata.llms.md#thm-run-last) of `(run table s xs)` is $\delta^*(s, w)$, where $\delta$ is the transition function of the [DFA](../chapters/dfa.llms.md#def-dfa) that `table` holds, and `accepts?` in [Example 7](#exm-racket-accepts) tests whether that state is accepting.

> **NOTE:**
>
> **Example 8 (The numeral checker as a Racket table)** This table holds the [DFA](../chapters/dfa.llms.md#def-dfa) of [Solution](../chapters/dfa.llms.md#sol-decimal-numeral) in the form of [Exercise 2](#exr-racket-step), with `'digit` for the input $\mathtt{d}$ and `'point` for the input $\mathtt{.}$:
>
> Show code
>
> ``` racket
> (define numeral-table
>   '((n0 (digit n1) (point n4))
>     (n1 (digit n1) (point n2))
>     (n2 (digit n3) (point n4))
>     (n3 (digit n3) (point n4))
>     (n4 (digit n4) (point n4))))
>
> (run numeral-table 'n0 '(digit digit point digit))
> ; '(n0 n1 n1 n2 n3)
> ```
>
> The result, from `run` of [Example 6](#exm-racket-run), is [the run on](../chapters/dfa.llms.md#exm-numeral-runs) $\mathtt{dd.d}$.

> **NOTE:**
>
> **Example 9 (Turning characters into inputs)** The function `classify` takes a character `c` and returns the input of the numeral checker ([Example 8](#exm-racket-numeral-table)) that `c` stands for, or `'other` if there is none:
>
> Show code
>
> ``` racket
> (define (classify c)
>   (cond [(char<=? #\0 c #\9) 'digit]
>         [(char=? c #\.) 'point]
>         [else 'other]))
>
> (map classify (string->list "3.d"))
> ; '(digit point other)
> ```
>
> `(char<=? #\0 c #\9)` is true when `c` is one of the ten digits 0 to 9.

> **NOTE:**
>
> **Example 10 (Checking numerals in Racket)** The function `numeral?` takes a [string](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) `text` and returns `#t` if it is a numeral, and `#f` otherwise. It uses `classify` from [Example 9](#exm-racket-classify), `numeral-table` from [Example 8](#exm-racket-numeral-table), and `accepts?` from [Example 7](#exm-racket-accepts):
>
> Show code
>
> ``` racket
> (define (numeral? text)
>   (let ([xs (map classify (string->list text))])
>     (and (not (member 'other xs))
>          (accepts? numeral-table 'n0 '(n1 n3) xs))))
>
> (map numeral? '("3.14" "2026" "7." ".5"))
> ; '(#t #t #f #f)
> ```

> **NOTE:**
>
> *Remark 5* (The parts of `classify` and `numeral?`). The functions of [Example 9](#exm-racket-classify) and [Example 10](#exm-racket-numeral) use these parts of Racket:
>
> - `cond` is as in [Example: Choosing between cases in Racket](../chapters/expression-trees.llms.md#exm-racket-cond).
> - `(map f L)` applies `f` to each [element](https://morrison-lab.github.io/mcs/chapters/sets.html#def-element) of the [list](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-list) `L`.
> - `(and p q)` is `#f` if `p` is `#f`, and is `q` otherwise.
>
> So `numeral?` returns `#f` for a text with an `'other` character, without running the [DFA](../chapters/dfa.llms.md#def-dfa).

> **NOTE:**
>
> **Example 11 (Strings that are not numerals)** None of these four [strings](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string) is a numeral ([Example 10](#exm-racket-numeral)):
>
> Show code
>
> ``` racket
> (map numeral? '("1.2.3" "d.d" "-3" "\u00BD"))
> ; '(#f #f #f #f)
> ```
>
> - `"1.2.3"` has a second point.
> - The letter in `"d.d"` and the sign in `"-3"` become `'other`.
> - The one character of `"\u00BD"`, the fraction one half, becomes `'other` too, even though Racket’s `char-numeric?` counts it as numeric.

> **NOTE:**
>
> - Margaret Fleck’s [*Building Blocks for Theoretical Computer Science*](https://mfleck.cs.illinois.edu/building-blocks/index-sp2020.html) covers state diagrams in Chapter 19.
> - Miller’s [*Discrete Mathematics for Computer Science*](https://icsatkcc.github.io/DM4CS/dm4cs.html) covers [finite-state automata](https://icsatkcc.github.io/DM4CS/s-finite-state-automata.html) in Section 17.3 and [their relation to regular languages](https://icsatkcc.github.io/DM4CS/sec-FSA-and-Regular-Languages.html) in Section 17.4.

> **NOTE:**
>
> - Jeff Erickson’s [*Models of Computation* notes](https://jeffe.cs.illinois.edu/teaching/algorithms/), for the University of Illinois course CS 374, cover strings, regular languages, and deterministic and nondeterministic finite automata in more depth.
> - Anil Maheshwari and Michiel Smid’s [*Introduction to Theory of Computation*](https://cglab.ca/~michiel/TheoryOfComputation/), a free textbook for their course at Carleton University, covers deterministic and nondeterministic finite automata, regular expressions and the pumping lemma in Chapter 2, with exercises at the end of the chapter, then goes on to context-free languages, Turing machines, decidability and complexity.

> **NOTE:**
>
> - Alan Doerr and Kenneth Levasseur’s [*Applied Discrete Structures*](https://discretemath.org/) treats automata as algebraic structures in Chapter 14.
> - Michael Sipser’s [*Introduction to the Theory of Computation*](https://math.mit.edu/~sipser/book.html) (3rd ed., Cengage, 2012), a standard upper-division textbook, covers finite automata, nondeterminism, regular expressions and nonregular languages in Chapter 1, then goes on to context-free languages, Turing machines, computability and complexity.

> **NOTE:**
>
> - Marco Morazán’s [*Programming-Based Formal Languages and Automata Theory: Design, Implement, Validate, and Prove*](https://doi.org/10.1007/978-3-031-43973-5) (Springer, 2024) teaches the theory by programming: readers build and test automata in FSM, a language embedded in [Racket](https://racket-lang.org/). It is a commercial book, not free. The Racket website lists it among its [books](https://racket-lang.org/books.html).

# Definitions on this page

- [Definition 1 (State-transition table)](#def-transition-table)

# References

\[1\]

Wikipedia contributors, “State-transition table — Wikipedia, the free encyclopedia.” 2026. Available: <https://en.wikipedia.org/wiki/State-transition_table>

Back to top
