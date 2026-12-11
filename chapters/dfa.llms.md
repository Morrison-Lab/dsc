# Deterministic Finite Automata

Code

Deterministic finite automata, their languages, dead states and complements, and designing one

Published

Last modified: 2026-12-10 19:04:32 (PST)

> **NOTE:**
>
> Accepting a string when the machine ends in an accepting state follows the course’s handout on graph extensions. Languages, dead states and complements are added here. The notes do not cover nondeterministic automata or regular expressions, so these pages do not either. The examples, the exercises and the proofs are new.

# 1 Deterministic finite automata

> **NOTE:**
>
> **Exercise 1 (Every a needs a b)** A program reads a string ([Definition 4 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)) of the symbols $\mathtt{a}$ and $\mathtt{b}$, and must check that every $\mathtt{a}$ in it is immediately followed by a $\mathtt{b}$. Which of these strings pass the check?
>
> $$\mathtt{abab}, \quad \mathtt{aab}, \quad \mathtt{ba}, \quad \mathtt{bbab}, \quad \lambda$$

> **NOTE:**
>
> *Solution 1*. The strings $\mathtt{abab}$ and $\mathtt{bbab}$ pass: each of their $\mathtt{a}$s has a $\mathtt{b}$ right after it. The empty string $\lambda$ passes too, since it has no $\mathtt{a}$ that could fail. The string $\mathtt{aab}$ fails, because its first $\mathtt{a}$ is followed by an $\mathtt{a}$, and $\mathtt{ba}$ fails, because its $\mathtt{a}$ is followed by nothing.
>
> To check a string from left to right, the program only has to remember one of three things about what it has read so far: that every $\mathtt{a}$ so far has its $\mathtt{b}$, that the last symbol was an $\mathtt{a}$ still waiting for its $\mathtt{b}$, or that the check has already failed.

> **NOTE:**
>
> **Definition 1 (Deterministic finite automaton (DFA))** A **deterministic finite automaton**, or **DFA**, ([Wikipedia contributors 2026a](#ref-wikipedia_deterministic_finite_automaton)) $M = (S, \Sigma, \delta, s_0, F)$ is a state machine $(S, \Sigma, \delta, s_0)$ ([Definition: State machine](../chapters/automata.llms.md#def-state-machine)) together with a subset ([Definition 15 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset)) $F \subseteq S$, whose elements are called *accepting states*. Its state diagram is the state diagram ([Definition: State diagram](../chapters/automata.llms.md#def-state-diagram)) of the state machine, with each accepting state drawn as a double circle.
>
> It is *deterministic* because each state and input give exactly one next state, $\delta(s, x)$.

> **NOTE:**
>
> **Example 1 (A DFA for every a needing a b)** [Figure 1](#fig-pairs) is the state diagram of the DFA ([Definition 1](#def-dfa)) $A = (S, \Sigma, \delta, q_0, F)$ with $S = {\mathopen{}\left\{q_0, q_1, q_2\right\}\mathclose{}}$, $\Sigma = {\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}$, $F = {\mathopen{}\left\{q_0\right\}\mathclose{}}$ and
>
> $$\begin{aligned}
> \delta(q_0, \mathtt{a}) &= q_1, & \delta(q_0, \mathtt{b}) &= q_0,
> \\
> \delta(q_1, \mathtt{a}) &= q_2, & \delta(q_1, \mathtt{b}) &= q_0,
> \\
> \delta(q_2, \mathtt{a}) &= q_2, & \delta(q_2, \mathtt{b}) &= q_2.
> \end{aligned}$$
>
> Its states are the three things to remember in [Solution 1](#sol-pairs): $q_0$ for “every $\mathtt{a}$ so far has its $\mathtt{b}$”, $q_1$ for “the last symbol was an $\mathtt{a}$ still waiting”, and $q_2$ for “the check has failed”.
>
> [![Three circles in a row labeled q0, q1 and q2. An arrow from the left, starting at no circle, points to q0, which is drawn as a double circle. q0 has a loop labeled b. An arrow labeled a goes from q0 to q1, and an arrow labeled b goes back from q1 to q0. An arrow labeled a goes from q1 to q2, and q2 has a loop labeled a,b.](../images/automata-pairs.png)](../images/automata-pairs.png "Figure 1: The DFA A, which checks that every \mathtt{a} is followed by a \mathtt{b}.")
>
> Figure 1: The DFA $A$, which checks that every $\mathtt{a}$ is followed by a $\mathtt{b}$.

> **NOTE:**
>
> **Definition 2 (Accepting a string)** A DFA ([Definition 1](#def-dfa)) $M = (S, \Sigma, \delta, s_0, F)$ **accepts** a string $w \in \Sigma^*$ ([Definition 4 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)) ([Wikipedia contributors 2026a](#ref-wikipedia_deterministic_finite_automaton)) if $\delta^*(s_0, w) \in F$, where $\delta^*$ is the extended transition function ([Definition: Extended transition function](../chapters/automata.llms.md#def-extended-transition)). Otherwise $M$ *rejects* $w$. By [Theorem: A run ends where the extended transition function says](../chapters/automata.llms.md#thm-run-last), $M$ accepts $w$ exactly when the run ([Definition: Run](../chapters/automata.llms.md#def-run)) of $M$ on $w$ ends at an accepting state.

> **NOTE:**
>
> **Example 2 (Tracing three strings)** These are the runs ([Definition: Run](../chapters/automata.llms.md#def-run)) of the DFA $A$ of [Example 1](#exm-pairs-dfa) on three strings of [Exercise 1](#exr-pairs):
>
> | string          | run                       | last state | verdict |
> |:----------------|:--------------------------|:----------:|:--------|
> | $\mathtt{abab}$ | $q_0, q_1, q_0, q_1, q_0$ |   $q_0$    | accepts |
> | $\mathtt{aab}$  | $q_0, q_1, q_2, q_2$      |   $q_2$    | rejects |
> | $\mathtt{ba}$   | $q_0, q_0, q_1$           |   $q_1$    | rejects |
>
> So $A$ accepts ([Definition 2](#def-accept)) $\mathtt{abab}$, which passes the check of [Exercise 1](#exr-pairs), and rejects $\mathtt{aab}$ and $\mathtt{ba}$, which fail it. Its run on $\lambda$ is $q_0$ alone, so it accepts $\lambda$.

> **NOTE:**
>
> **Example 3 (The door as a DFA)** Choosing the accepting states $F = {\mathopen{}\left\{\text{open}\right\}\mathclose{}}$ makes the door ([Example: The door as a state machine](../chapters/automata.llms.md#exm-door-machine)) a DFA ([Definition 1](#def-dfa)), $D$, drawn in [Figure 2](#fig-door-dfa). It accepts ([Definition 2](#def-accept)) the strings after which the door is open. For example, it accepts $\mathtt{o}$, $\mathtt{luo}$ and $\mathtt{ol}$, whose runs end at open, and rejects $\lambda$, $\mathtt{oc}$ and $\mathtt{lo}$, whose runs end at closed, closed and locked.
>
> [![The state diagram of the door again: three circles labeled locked, closed and open, with the same arrows and loops as before, and an arrow from below pointing to closed. Now the circle labeled open is a double circle.](../images/automata-door-dfa.png)](../images/automata-door-dfa.png "Figure 2: The door as a DFA whose one accepting state is open.")
>
> Figure 2: The door as a DFA whose one accepting state is open.

> **NOTE:**
>
> **Definition 3 (Language)** A **[language](https://en.wiktionary.org/wiki/language)** over an alphabet $\Sigma$ ([Definition 3 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-alphabet)) ([Wikipedia contributors 2026b](#ref-wikipedia_formal_language)) is a subset ([Definition 15 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-subset)) of $\Sigma^*$, the set of all strings over $\Sigma$ ([Definition 4 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)).

> **NOTE:**
>
> **Example 4 (Languages over a and b)** Let $\Sigma = {\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}$. Each of these sets is a language ([Definition 3](#def-formal-language)) over $\Sigma$:
>
> - the empty set $\emptyset$ ([Definition 8 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-empty-set)), which has no strings;
> - ${\mathopen{}\left\{\lambda\right\}\mathclose{}}$, which has one string, the empty string;
> - ${\mathopen{}\left\{\mathtt{b}, \mathtt{ba}, \mathtt{baa}\right\}\mathclose{}}$, which has three strings;
> - the set of strings with an even number of symbols, which is infinite;
> - $\Sigma^*$ itself.
>
> The first two are different languages: $\emptyset$ has no elements, and ${\mathopen{}\left\{\lambda\right\}\mathclose{}}$ has one.

> **NOTE:**
>
> **Definition 4 (Language of an automaton)** The **language** of a DFA $M = (S, \Sigma, \delta, s_0, F)$ ([Definition 1](#def-dfa)) ([Wikipedia contributors 2026a](#ref-wikipedia_deterministic_finite_automaton)) is the language ([Definition 3](#def-formal-language))
>
> $$L(M) = {\mathopen{}\left\{w \in \Sigma^* : M \text{ accepts } w\right\}\mathclose{}}$$
>
> of the strings that $M$ accepts ([Definition 2](#def-accept)).

> **NOTE:**
>
> **Example 5 (The language of the door)** The language ([Definition 4](#def-automaton-language)) $L(D)$ of the door DFA ([Example 3](#exm-door-dfa)) is the set of strings over ${\mathopen{}\left\{\mathtt{o}, \mathtt{c}, \mathtt{l}, \mathtt{u}\right\}\mathclose{}}$ after which the door is open. So $\mathtt{o}, \mathtt{luo}, \mathtt{ol} \in L(D)$ and $\lambda, \mathtt{oc}, \mathtt{lo} \notin L(D)$. Every string in $L(D)$ contains an $\mathtt{o}$, since a run starts at closed, and the only arrow into open from another state is labeled $\mathtt{o}$. The converse fails: $\mathtt{oc}$ contains an $\mathtt{o}$ but is not in $L(D)$.

> **NOTE:**
>
> **Theorem 1 (The language of the a-and-b checker)** The language ([Definition 4](#def-automaton-language)) of the DFA $A$ of [Example 1](#exm-pairs-dfa) is
>
> $$L(A) = {\mathopen{}\left\{w \in {\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}^* : \text{every } \mathtt{a} \text{ in } w \text{ is immediately followed by a } \mathtt{b}\right\}\mathclose{}}.$$

> **NOTE:**
>
> *Proof*. Sort the strings over ${\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}$ into three classes:
>
> - class 0: no two $\mathtt{a}$s in a row, and not ending in $\mathtt{a}$;
> - class 1: no two $\mathtt{a}$s in a row, and ending in $\mathtt{a}$;
> - class 2: two $\mathtt{a}$s in a row somewhere.
>
> Every string is in exactly one class. A string has every $\mathtt{a}$ immediately followed by a $\mathtt{b}$ exactly when it is in class 0, since an $\mathtt{a}$ that is not followed by a $\mathtt{b}$ is followed either by an $\mathtt{a}$ (class 2) or by nothing (class 1). Let $P(w)$ be the statement
>
> $$\text{if } w \text{ is in class } k, \text{ then } \delta^*(q_0, w) = q_k.$$
>
> We prove $P(w)$ for every $w$ by structural induction ([Definition 10 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-structural-induction)) on the recursive definition of strings ([Definition 4 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-string)).
>
> **Base case.** The empty string $\lambda$ is in class 0, and $\delta^*(q_0, \lambda) = q_0$ ([Definition: Extended transition function](../chapters/automata.llms.md#def-extended-transition)), so $P(\lambda)$ holds.
>
> **Inductive step.** Suppose $P(w)$, and let $x \in {\mathopen{}\left\{\mathtt{a}, \mathtt{b}\right\}\mathclose{}}$. By [Definition: Extended transition function](../chapters/automata.llms.md#def-extended-transition), $\delta^*(q_0, w x) = \delta\mathopen{}\left(\delta^*(q_0, w), x\right)\mathclose{}$. We split into cases on the class of $w$.
>
> - $w$ in class 0. By $P(w)$, $\delta^*(q_0, w) = q_0$. Since $w$ does not end in $\mathtt{a}$, adding $x$ makes no two $\mathtt{a}$s in a row, so $w x$ has none, as $w$ has none. If $x = \mathtt{a}$, then $w x$ is in class 1, and $\delta(q_0, \mathtt{a}) = q_1$. If $x = \mathtt{b}$, then $w x$ is in class 0, and $\delta(q_0, \mathtt{b}) = q_0$.
> - $w$ in class 1. By $P(w)$, $\delta^*(q_0, w) = q_1$. If $x = \mathtt{a}$, then $w x$ ends in two $\mathtt{a}$s, so it is in class 2, and $\delta(q_1, \mathtt{a}) = q_2$. If $x = \mathtt{b}$, then $w x$ still has no two $\mathtt{a}$s in a row and ends in $\mathtt{b}$, so it is in class 0, and $\delta(q_1, \mathtt{b}) = q_0$.
> - $w$ in class 2. By $P(w)$, $\delta^*(q_0, w) = q_2$. Then $w x$ has two $\mathtt{a}$s in a row too, so it is in class 2, and $\delta(q_2, x) = q_2$.
>
> In every case $\delta^*(q_0, w x) = q_k$ for the class $k$ of $w x$, so $P(w x)$ holds. By structural induction, $P(w)$ holds for every string $w$.
>
> Now let $w$ be any string, in class $k$. By $P(w)$, $\delta^*(q_0, w) = q_k$, and $A$ accepts $w$ ([Definition 2](#def-accept)) exactly when $q_k \in F = {\mathopen{}\left\{q_0\right\}\mathclose{}}$, that is, when $k = 0$. So $A$ accepts exactly the strings of class 0, which are the strings with every $\mathtt{a}$ immediately followed by a $\mathtt{b}$.

> **NOTE:**
>
> **Definition 5 (Dead state)** A **[dead](https://en.wiktionary.org/wiki/dead) [state](https://en.wiktionary.org/wiki/state)** of a DFA $M = (S, \Sigma, \delta, s_0, F)$ ([Definition 1](#def-dfa)) is a state $d \notin F$ with $\delta(d, x) = d$ for every input $x \in \Sigma$.

> **NOTE:**
>
> **Example 6 (The dead state of the checker)** In the DFA $A$ of [Example 1](#exm-pairs-dfa), $q_2$ is a dead state ([Definition 5](#def-dead-state)): it is not accepting, and both of its arrows lead back to it. Once a run ([Definition: Run](../chapters/automata.llms.md#def-run)) reaches $q_2$, every later state of the run is $q_2$, so the run ends at $q_2$ and $A$ rejects the string. For example, $A$ rejects every string that starts with $\mathtt{aa}$, whatever comes after it.

> **NOTE:**
>
> **Theorem 2 (Swapping the accepting states)** Let $M = (S, \Sigma, \delta, s_0, F)$ be a DFA ([Definition 1](#def-dfa)), and let
>
> $$M' = (S, \Sigma, \delta, s_0, S \setminus F)$$
>
> be the DFA with the same states, inputs, transitions and initial state, whose accepting states are the states that are not accepting in $M$. Then $L(M')$ ([Definition 4](#def-automaton-language)) is the complement ([Definition 40 in Sets (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/sets.html#def-complement)) $\Sigma^* \setminus L(M)$ of $L(M)$ in $\Sigma^*$.

> **NOTE:**
>
> *Proof*. The extended transition function $\delta^*$ ([Definition: Extended transition function](../chapters/automata.llms.md#def-extended-transition)) is built from $S$, $\Sigma$ and $\delta$ alone, so $M$ and $M'$ have the same $\delta^*$. Let $w \in \Sigma^*$. By the language of a DFA ([Definition 4](#def-automaton-language)) and the definition of accepting ([Definition 2](#def-accept)),
>
> $$\begin{aligned}
> w \in L(M')
> &\iff M' \text{ accepts } w
> && \text{(language of a DFA)}
> \\&\iff \delta^*(s_0, w) \in S \setminus F
> && \text{(definition of accepting)}
> \\&\iff \delta^*(s_0, w) \notin F
> && \text{(since } \delta^*(s_0, w) \in S \text{)}
> \\&\iff M \text{ does not accept } w
> && \text{(definition of accepting)}
> \\&\iff w \notin L(M).
> && \text{(language of a DFA)}
> \end{aligned}$$
>
> So $L(M')$ is the set of strings in $\Sigma^*$ that are not in $L(M)$.
>
> The step from $\delta^*(s_0, w) \in S \setminus F$ to $\delta^*(s_0, w) \notin F$ uses that $\delta$ is a function on all of $S \times \Sigma$, so that $\delta^*(s_0, w)$ is a state of $S$ for every string $w$. Some drawings of automata leave out a dead state ([Definition 5](#def-dead-state)) and the arrows into it, so that some states have no arrow for some input. Swapping the accepting states of such a drawing does not give the complement: a string whose run would enter the missing dead state is rejected before and after the swap. Put the dead state back before swapping.

> **NOTE:**
>
> **Example 7 (The strings that fail the check)** Swapping the accepting states of the DFA $A$ of [Example 1](#exm-pairs-dfa) gives the DFA $A'$ of [Figure 3](#fig-pairs-complement), whose accepting states are $q_1$ and $q_2$. By [Theorem 2](#thm-complement-dfa) and [Theorem 1](#thm-pairs-language), $A'$ accepts exactly the strings in which some $\mathtt{a}$ is not immediately followed by a $\mathtt{b}$: those with two $\mathtt{a}$s in a row, and those that end in $\mathtt{a}$. It accepts $\mathtt{aab}$ and $\mathtt{ba}$ and rejects $\mathtt{abab}$ and $\lambda$. In $A'$, the state $q_2$ is no longer a dead state ([Definition 5](#def-dead-state)), since it is accepting.
>
> [![The same three circles and arrows as the checker A: an arrow from the left points to q0, q0 has a loop labeled b, arrows labeled a and b go from q0 to q1 and back, an arrow labeled a goes from q1 to q2, and q2 has a loop labeled a,b. Now q0 is a single circle, and q1 and q2 are double circles.](../images/automata-pairs-complement.png)](../images/automata-pairs-complement.png "Figure 3: The DFA A', which accepts the strings that A rejects.")
>
> Figure 3: The DFA $A'$, which accepts the strings that $A$ rejects.

# 2 Designing a DFA

> **NOTE:**
>
> **Exercise 2 (Recognizing decimal numerals)** A program reads numbers written with digits and at most one decimal point. To keep the alphabet small, write $\mathtt{d}$ for any one of the ten digits, so the alphabet ([Definition 3 in Recursion (Math for Computer Science)](https://morrison-lab.github.io/mcs/chapters/recursion.html#def-alphabet)) is $\Sigma = {\mathopen{}\left\{\mathtt{d}, \mathtt{.}\right\}\mathclose{}}$. A *numeral* is one or more $\mathtt{d}$s, optionally followed by a point $\mathtt{.}$ and one or more $\mathtt{d}$s. So $\mathtt{d}$, $\mathtt{ddd}$ and $\mathtt{dd.d}$ are numerals, and $\lambda$, $\mathtt{.d}$, $\mathtt{d.}$ and $\mathtt{d.d.d}$ are not.
>
> Draw the state diagram of a DFA ([Definition 1](#def-dfa)) whose language ([Definition 4](#def-automaton-language)) is the set of numerals.

> **NOTE:**
>
> *Solution 2*. Read from left to right, a numeral goes through four stages, and a string that is not a numeral can go wrong at any point. Give the DFA one state for each thing it has to remember:
>
> - $n_0$: nothing has been read yet;
> - $n_1$: one or more $\mathtt{d}$s and nothing else, which is a numeral, so $n_1$ is accepting;
> - $n_2$: one or more $\mathtt{d}$s and then a point, which is not a numeral yet;
> - $n_3$: one or more $\mathtt{d}$s, a point and one or more $\mathtt{d}$s, which is a numeral, so $n_3$ is accepting;
> - $n_4$: the string has already gone wrong, which is a dead state ([Definition 5](#def-dead-state)).
>
> A $\mathtt{d}$ moves $n_0$ to $n_1$ and $n_2$ to $n_3$, and keeps $n_1$ at $n_1$ and $n_3$ at $n_3$. A point moves $n_1$ to $n_2$. A point anywhere else goes wrong: at the start, right after another point, or after the digits that follow a point. [Figure 4](#fig-numeral) draws this DFA. For example, its run ([Definition: Run](../chapters/automata.llms.md#def-run)) on $\mathtt{dd.d}$ is $n_0, n_1, n_1, n_2, n_3$, which ends at an accepting state, and its run on $\mathtt{d.}$ is $n_0, n_1, n_2$, which does not.
>
> [![Five circles. Four of them are in a row labeled n0, n1, n2 and n3, and n4 is below the middle of the row. An arrow from the left, starting at no circle, points to n0. Arrows go from n0 to n1 labeled d, from n1 to n2 labeled with a point, and from n2 to n3 labeled d. n1 and n3 are double circles, and each has a loop labeled d. Arrows labeled with a point go from n0, n2 and n3 down to n4, and n4 has a loop labeled d and point.](../images/automata-numeral.png)](../images/automata-numeral.png "Figure 4: A DFA whose language is the set of numerals.")
>
> Figure 4: A DFA whose language is the set of numerals.

> **NOTE:**
>
> *Remark 1* (Designing a DFA). [Solution 2](#sol-decimal-numeral) follows a method that works for many languages ([Definition 3](#def-formal-language)):
>
> 1.  Read a string from left to right, and ask what has to be remembered about the part read so far to decide the rest.
> 2.  Make one state for each different thing to remember, and add a dead state ([Definition 5](#def-dead-state)) if a string can go wrong in a way that no later input repairs.
> 3.  Make a state accepting when the part read so far, on its own, is in the language.
> 4.  For each state and each input, decide which state the input leads to.
> 5.  Check the DFA on short strings that should be accepted and on short strings that should be rejected.
>
> A DFA has finitely many states, so this works only when finitely many things need to be remembered.

> **NOTE:**
>
> **Example 8 (Counting 0s modulo 3)** Consider the strings over ${\mathopen{}\left\{\mathtt{0}, \mathtt{1}\right\}\mathclose{}}$ whose number of $\mathtt{0}$s leaves remainder 2 when it is divided by 3: 2, 5, 8, and so on. To design a DFA ([Definition 1](#def-dfa)) whose language is this set of strings, it is enough to remember the remainder of the number of $\mathtt{0}$s read so far when it is divided by 3. So the DFA $T$ of [Figure 5](#fig-zeros-mod-3) has three states, $t_0$, $t_1$ and $t_2$, with $t_k$ standing for “the remainder is $k$”. A $\mathtt{1}$ does not change the count, so it keeps each state where it is. A $\mathtt{0}$ adds one to the count, so it moves $t_0$ to $t_1$, $t_1$ to $t_2$, and $t_2$ back to $t_0$. The initial state is $t_0$, since no $\mathtt{0}$s have been read, and $t_2$ is the one accepting state.
>
> The run ([Definition: Run](../chapters/automata.llms.md#def-run)) of $T$ on $\mathtt{1001}$ is $t_0, t_0, t_1, t_2, t_2$, so $T$ accepts that string, which has two $\mathtt{0}$s. The run on $\mathtt{0100}$ is $t_0, t_1, t_1, t_2, t_0$, so $T$ rejects it, since it has three $\mathtt{0}$s. $T$ rejects $\lambda$, which has no $\mathtt{0}$s, and accepts $\mathtt{00000}$, which has five. No state of $T$ is a dead state ([Definition 5](#def-dead-state)), since $\delta(t_k, \mathtt{0})$ is a different state from $t_k$ for each $k$.
>
> [![Three circles at the corners of a triangle: t0 at the bottom left, t1 at the top and t2 at the bottom right. An arrow from the left, starting at no circle, points to t0. t2 is a double circle. Each circle has a loop labeled 1. Arrows labeled 0 go from t0 to t1, from t1 to t2, and from t2 to t0.](../images/automata-zeros-mod-3.png)](../images/automata-zeros-mod-3.png "Figure 5: The DFA T, which accepts the strings whose number of \mathtt{0}s leaves remainder 2 when divided by 3.")
>
> Figure 5: The DFA $T$, which accepts the strings whose number of $\mathtt{0}$s leaves remainder 2 when divided by 3.

# Definitions on this page

- [Definition 1 (Deterministic finite automaton (DFA))](#def-dfa)
- [Definition 2 (Accepting a string)](#def-accept)
- [Definition 3 (Language)](#def-formal-language)
- [Definition 4 (Language of an automaton)](#def-automaton-language)
- [Definition 5 (Dead state)](#def-dead-state)

# References

Wikipedia contributors. 2026a. *Deterministic Finite Automaton — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Deterministic_finite_automaton>.

Wikipedia contributors. 2026b. *Formal Language — Wikipedia, the Free Encyclopedia*. <https://en.wikipedia.org/wiki/Formal_language>.

Back to top
