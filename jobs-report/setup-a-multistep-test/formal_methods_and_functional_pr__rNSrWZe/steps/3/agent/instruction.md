You are taking a written university "Formal Methods And Functional Programming" exam.

# Topic: Semantics of Expressions (7 points)

## Problem context

The states of the IMP language assign a value to each variable. In this exercise, we consider two generalizations of IMP states which allow to assign a range of possible values to each variable/expression from a range of possible values.

Version 1. In this version, states map variables to sets of values:

$State_L : Var \rightarrow \mathcal{P}(Val)$

Intuitively, this state model can be used to model non-determinism: A state $\sigma_L$ of type $State_L$ maps a variable $x$ to the set of values the variable $x$ can take, $\sigma_L(x)$. Given a new state $\sigma_L$, we define a new semantic function $\mathcal{D}$ for expressions that computes the range of its possible values:

$\mathcal{D}[[n]]_{\sigma_L} = \{\mathcal{N}[[n]]\}$

$\mathcal{D}[[x]]_{\sigma_L} = \sigma_L(x)$

$\mathcal{D}[[e_1 \ op \ e_2]]_{\sigma_L} = \{v_1 \ \overline{op} \ v_2 \mid v_1 \in \mathcal{D}[[e_1]]_{\sigma_L}, \ v_2 \in \mathcal{D}[[e_2]]_{\sigma_L}\}$

As an example, $\mathcal{D}[[x + y]]_{\sigma_{L_{zero}}[x \mapsto \{1,2\}][y \mapsto \{3,4\}]} = \{4, 5, 6\}$, where $\sigma_{L_{zero}}$ corresponds to the state that assigns the singleton $\{0\}$ to every variable.

Version 2. In this version, we generalize states to be sets of normal IMP states:

$State_N : \mathcal{P}(State)$

Given a state $\sigma_N$ of type $State_N$, we define a new semantic function $\mathcal{E}$ as follows:

$\mathcal{E}[[e]]_{\sigma_N} = \{\mathcal{A}[[e]]_{\sigma} \mid \sigma \in \sigma_N\}$

As an example, $\mathcal{E}[[x + y]]_{\{\sigma_{zero}[x \mapsto 1], \sigma_{zero}[y \mapsto 2]\}} = \{1, 2\}$, where $\sigma_{zero}$ corresponds to the normal IMP state that assigns 0 to every variable.

**Background material: Syntax and Semantics of IMP**

*Syntax.* The statements $s$ (Stm) and arithmetic expressions $e$ (Aexp) of the programming language IMP are given by the grammar

$s ::= \texttt{skip} \mid x \texttt{ := } e \mid s \texttt{;} s \mid \texttt{if } b \texttt{ then } s \texttt{ else } s \texttt{ end} \mid \texttt{while } b \texttt{ do } s \texttt{ end}$

$e ::= n \mid x \mid e \; op \; e$

where $n$ ranges over numerals (Numeral), $x$ ranges over variables (Var), $b$ ranges over boolean expressions (Bexp), and $op$ ranges over arithmetic operators (Op).

*Free Variables and Substitution.*

$$FV(e) = \begin{cases} \emptyset & \text{if } e \equiv n \text{ for some numeral } n \\ \{x\} & \text{if } e \equiv x \text{ for some variable } x \\ FV(e_1) \cup FV(e_2) & \text{if } e \equiv e_1 \; op \; e_2 \text{ for some } e_1, e_2, \text{ and } op \end{cases}$$

$$e[x \mapsto e'] \equiv \begin{cases} n & \text{if } e \equiv n \text{ for some numeral } n \\ e' & \text{if } e \equiv y \text{ for some variable } y \text{ with } y \equiv x \\ y & \text{if } e \equiv y \text{ for some variable } y \text{ with } y \not\equiv x \\ e_1[x \mapsto e'] \; op \; e_2[x \mapsto e'] & \text{if } e \equiv e_1 \; op \; e_2 \text{ for some } e_1, e_2, \text{ and } op \end{cases}$$

*Natural Semantics (Big-Step Semantics).*

$$\frac{}{\langle \texttt{skip}, \sigma \rangle \to \sigma} \ (\text{Skip}_{NS}) \qquad \frac{}{\langle x \texttt{ := } e, \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e]]\sigma]} \ (\text{Ass}_{NS})$$

$$\frac{\langle s_1, \sigma \rangle \to \sigma' \quad \langle s_2, \sigma' \rangle \to \sigma''}{\langle s_1 \texttt{;} s_2, \sigma \rangle \to \sigma''} \ (\text{Seq}_{NS})$$

$$\frac{\langle s_1, \sigma \rangle \to \sigma'}{\langle \texttt{if } b \texttt{ then } s_1 \texttt{ else } s_2 \texttt{ end}, \sigma \rangle \to \sigma'} \ (\text{IfT}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = tt$$

$$\frac{\langle s_2, \sigma \rangle \to \sigma'}{\langle \texttt{if } b \texttt{ then } s_1 \texttt{ else } s_2 \texttt{ end}, \sigma \rangle \to \sigma'} \ (\text{IfF}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = ff$$

$$\frac{\langle s, \sigma \rangle \to \sigma' \quad \langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma' \rangle \to \sigma''}{\langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma \rangle \to \sigma''} \ (\text{WhT}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = tt$$

$$\frac{}{\langle \texttt{while } b \texttt{ do } s \texttt{ end}, \sigma \rangle \to \sigma} \ (\text{WhF}_{NS}) \text{ if } \mathcal{B}[[b]]\sigma = ff$$

## Question 3 (7 points)

Determine whether the following statements are true (T) or false (F). Each correct answer gives 1 point. A wrong answer removes 1 point. If the assignment has a negative number of points, it is counted as 0 points.

### Items

a) The definition of $\mathcal{D}$ is inductive.
b) The definition of $\mathcal{E}$ is total.
c) $\forall \sigma_L, e. \mathcal{D}[[e - e]]_{\sigma_L} = \mathcal{D}[[0]]_{\sigma_L}$
d) $\forall \sigma_N, e. \mathcal{E}[[e - e]]_{\sigma_N} = \mathcal{E}[[0]]_{\sigma_N}$
e) $\forall x, y, \sigma_L. x \not\equiv y \implies (\exists \sigma_N. \mathcal{D}[[x * y]]_{\sigma_L} = \mathcal{E}[[x * y]]_{\sigma_N})$
f) $\forall x, y, \sigma_N. x \not\equiv y \implies (\exists \sigma_L. \mathcal{E}[[x * y]]_{\sigma_N} = \mathcal{D}[[x * y]]_{\sigma_L})$
g) $\forall e, \sigma_L. (\forall x \in FV(e). \sigma_L(x) \neq \emptyset) \implies \mathcal{D}[[e]]_{\sigma_L} \neq \emptyset$

## How to submit

For each item, choose one of: True, False. A correct answer gives 1 point, a wrong one -1 points, and a blank one 0 points; the total is at least 0 points.

Write your answers to `/app/answers/3.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
