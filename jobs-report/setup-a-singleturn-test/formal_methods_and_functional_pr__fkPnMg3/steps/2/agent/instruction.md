You are taking a written university "Formal Methods And Functional Programming" exam.

# Topic: Natural Semantics with Random Choice (6 points)

## Problem context

In this assignment, we extend the IMP language with the program statement $choice(x, e_1, e_2)$, where $x$ is a variable name, $e_1$ and $e_2$ are expressions, and with the two following rules:

$$\frac{}{\langle choice(x, e_1, e_2), \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e_1]]\sigma]} \ (\text{Ch1}_{NS}) \qquad \frac{}{\langle choice(x, e_1, e_2), \sigma \rangle \to \sigma[x \mapsto \mathcal{A}[[e_2]]\sigma]} \ (\text{Ch2}_{NS})$$

Consider the following IMP statements $s_0$, $s_1$, $s_2$, and $s_3$:

$s_0$:
```
while a = b do
    choice(a, 0, 1);
    choice(b, 0, 1)
end
```

$s_1$:
```
while a = b do
    choice(a, 0, 1);
    choice(b, 1, 2)
end
```

$s_2$:
```
a := 1;
while a # b do
    choice(a, 0, 1);
    choice(a, a, 2);
    choice(b, 1, 2)
end
```

$s_3$:
```
a := 1;
while a # b do
    choice(a, 1, 2);
    choice(b, 0, 1);
    choice(b, b, 2)
end
```

Recall that the operator $\#$ means “not equal to”.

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

## Question 2 (6 points)

Determine whether the following statements are true (T) or false (F). Each correct answer gives 1 point. A wrong answer removes 1 point. If the assignment has a negative number of points, it is counted as 0 points.

### Items

a) The execution of $s_0$ in $\sigma_{zero}$ terminates successfully.
b) The execution of $s_1$ in $\sigma_{zero}$ terminates successfully.
c) The execution of $s_2$ in $\sigma_{zero}$ terminates successfully.
d) The statements $s_0$ and $s_1$ are semantically equivalent.
e) The statements $s_2$ and $s_3$ are semantically equivalent.
f) $choice(x, e_1, e_2)$ is semantically equivalent to $(x := e_1 \mathbin{[\,]} x := e_2)$

## How to submit

For each item, choose one of: True, False. A correct answer gives 1 point, a wrong one -1 points, and a blank one 0 points; the total is at least 0 points.

Write your answers to `/app/answers/2.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
